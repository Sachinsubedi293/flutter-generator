"""
File Utilities
Handles file operations, directory creation, and code parsing
"""

import os
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class FileUtils:
    """Utility class for file operations"""

    @staticmethod
    def pascal_to_snake_case(name: str) -> str:
        """Convert PascalCase / camelCase to snake_case.

        Examples:
            'Welcome'   -> 'welcome'
            'Member'    -> 'member'
            'BlogPost'  -> 'blog_post'
            'MyClass'   -> 'my_class'
        """
        s1 = re.sub(r'(.)([A-Z][a-z]+)', r'\1_\2', name)
        return re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', s1).lower()

    @staticmethod
    def extract_all_classes_from_code(code: str) -> Dict[str, List[Tuple[str, str, bool]]]:
        """Parse *all* Dart class definitions from pasted code.

        Returns a dict mapping class-name → list of (type, field_name, nullable).
        The order preserves the order of classes as they appear in the source.
        """
        # Remove single-line and multi-line comments so they don't confuse the parser
        code_clean = re.sub(r'//[^\n]*', '', code)
        code_clean = re.sub(r'/\*.*?\*/', '', code_clean, flags=re.DOTALL)

        # Find each top-level "class Name { ... }" block using brace matching
        result: Dict[str, List[Tuple[str, str, bool]]] = {}
        pattern = re.compile(r'\bclass\s+(\w+)\s*(?:extends\s+\w+\s*)?(?:with\s+[\w,\s]+\s*)?(?:implements\s+[\w,\s]+\s*)?\{')

        for m in pattern.finditer(code_clean):
            class_name = m.group(1)
            start = m.end() - 1  # position of the opening '{'

            # Walk through to find the matching closing '}'
            depth = 0
            idx = start
            while idx < len(code_clean):
                ch = code_clean[idx]
                if ch == '{':
                    depth += 1
                elif ch == '}':
                    depth -= 1
                    if depth == 0:
                        break
                idx += 1

            class_body = code_clean[start + 1:idx]  # everything between { ... }
            fields = FileUtils._extract_fields_from_class_body(class_body)
            result[class_name] = fields

        return result

    @staticmethod
    def _extract_fields_from_class_body(body: str) -> List[Tuple[str, str, bool]]:
        """Extract (type, name, nullable) triples from the body of a single class."""
        fields: List[Tuple[str, str, bool]] = []
        seen: set = set()

        # ── 1. Explicit property declarations ──────────────────────────────────
        # Handles:  final String? name;   String name;   late int count;
        # Also handles annotation lines like  @JsonKey(...)  before the decl.
        prop_pat = re.compile(
            r'(?:@\w+\([^)]*\)\s*)?'              # optional annotation
            r'(?:final\s+|late\s+|static\s+)*'    # optional modifiers
            r'([\w]+(?:<[\w\s,<>?]+>)?)'           # type
            r'\s*(\?)?'                            # optional nullable marker
            r'\s+(\w+)\s*(?:=[^;]*)?\s*;'         # name, optional default, semicolon
        )
        for m in prop_pat.finditer(body):
            ftype = m.group(1).strip()
            nullable = m.group(2) == '?' if m.group(2) else False
            fname = m.group(3).strip()
            if fname in ('class', 'return', 'final', 'late', 'static', 'const', 'var'):
                continue
            if fname not in seen:
                fields.append((ftype, fname, nullable))
                seen.add(fname)

        # ── 2. Constructor  required this.name  /  this.name  params ───────────
        # Also handle typed constructor params:  required String name,
        # Pattern for  required Type? name,
        typed_param_pat = re.compile(
            r'required\s+([\w]+(?:<[\w\s,<>?]+>)?)\s*(\?)?\s+(\w+)\s*[,)}]'
        )
        for m in typed_param_pat.finditer(body):
            ftype = m.group(1).strip()
            nullable = m.group(2) == '?' if m.group(2) else False
            fname = m.group(3).strip()
            skip = {'class', 'this', 'super', 'return', 'factory', 'const'}
            if fname in skip or ftype in skip:
                continue
            if fname not in seen:
                fields.append((ftype, fname, nullable))
                seen.add(fname)

        # ── 3. `this.field` constructor parameters (no explicit type in param) ──
        this_pat = re.compile(r'(?:required\s+)?this\.(\w+)\s*[,){}]')
        for m in this_pat.finditer(body):
            fname = m.group(1)
            if fname in seen:
                continue
            # Try to find the declared type in the body
            type_search = re.search(
                rf'([\w]+(?:<[\w\s,<>?]+>)?)\s*(\?)?\s+{re.escape(fname)}\s*[;=,)]',
                body
            )
            if type_search:
                ftype = type_search.group(1).strip()
                nullable = type_search.group(2) == '?' if type_search.group(2) else False
                fields.append((ftype, fname, nullable))
                seen.add(fname)

        # De-dup while preserving order (in case patterns overlap)
        seen2: set = set()
        deduped = []
        for f in fields:
            k = f[1]
            if k not in seen2:
                seen2.add(k)
                deduped.append(f)
        return deduped

    @staticmethod
    def get_primary_and_sub_classes(
        all_classes: Dict[str, List[Tuple[str, str, bool]]]
    ) -> Tuple[Optional[str], Dict[str, List[Tuple[str, str, bool]]]]:
        """Identify the root/primary class and its sub-classes.

        The primary class is the one that is NOT used as a custom type inside
        another class.  If all classes reference each other (circular), or if
        there is only one class, the first class in insertion order is primary.

        Returns:
            (primary_class_name, {sub_class_name: fields, ...})
        """
        if not all_classes:
            return None, {}

        if len(all_classes) == 1:
            name = next(iter(all_classes))
            return name, {}

        # Build a set of class names that appear as types inside other classes
        referenced: set = set()
        for cls_name, fields in all_classes.items():
            for ftype, _fname, _nullable in fields:
                # Strip List<...> wrapper if present
                inner = re.sub(r'^List<(.+)>$', r'\1', ftype.strip())
                inner = inner.strip().rstrip('?')
                if inner in all_classes and inner != cls_name:
                    referenced.add(inner)

        # Primary = any class NOT referenced by another class
        candidates = [n for n in all_classes if n not in referenced]
        if candidates:
            primary = candidates[0]
        else:
            # Fallback: first class
            primary = next(iter(all_classes))

        sub_classes = {k: v for k, v in all_classes.items() if k != primary}
        return primary, sub_classes

    @staticmethod
    def extract_fields_from_code(code: str) -> List[Tuple[str, str, bool]]:
        """Extract fields from entity or model code.

        When the input contains one or more full class definitions the primary
        class's fields are returned (see ``extract_all_classes_from_code``).
        When no class keyword is found the code is treated as a bare field list
        and the legacy regex path is used as a fallback.

        Supports:
        1. final Type? name; / Type? name;
        2. this.name constructor parameters
        3. required this.name
        4. @JsonKey(...) final Type name;
        5. Freezed factory constructor fields
        """
        # ── Fast path: use the class-aware parser when possible ──────────────
        all_classes = FileUtils.extract_all_classes_from_code(code)
        if all_classes:
            primary, _ = FileUtils.get_primary_and_sub_classes(all_classes)
            if primary:
                return all_classes[primary]

        # ── Legacy fallback for bare field lists ─────────────────────────────
        fields = []
        seen_names: set = set()

        # Pattern 1: property declarations
        property_pattern = r'(?:@\w+\([^)]*\)\s*)?(?:final\s+|late\s+)?(\w+(?:<[\w\s,<>]+>)?)\s*(\??)\s+(\w+)\s*;'
        for match in re.finditer(property_pattern, code):
            field_type = match.group(1).strip()
            nullable_marker = match.group(2)
            field_name = match.group(3).strip()
            if field_name in ('class', 'extends', 'implements', 'with', 'factory', 'const'):
                continue
            if field_name not in seen_names:
                fields.append((field_type, field_name, nullable_marker == '?'))
                seen_names.add(field_name)

        # Pattern 2: this.name constructor parameters
        constructor_pattern = r'(?:required\s+)?this\.(\w+)\s*(?:=\s*[^,}\)]+)?[,}\)]'
        for field_name in re.findall(constructor_pattern, code):
            if field_name in seen_names:
                continue
            type_pattern = rf'(\w+(?:<[\w\s,<>]+>)?)\s*(\??)\s+{field_name}\s*;'
            type_match = re.search(type_pattern, code)
            if type_match:
                fields.append((type_match.group(1).strip(), field_name, type_match.group(2) == '?'))
                seen_names.add(field_name)

        # Pattern 3: Freezed factory constructor
        freezed_pattern = r'(?:required\s+)?(\w+(?:<[\w\s,<>]+>)?)\s*(\??)\s+(\w+)\s*[,}\)]'
        valid_types = {'int', 'double', 'String', 'bool', 'DateTime', 'dynamic', 'List', 'Map', 'Set', 'num', 'Object'}
        for match in re.finditer(freezed_pattern, code):
            field_type = match.group(1).strip()
            field_name = match.group(3).strip()
            if field_name in ('class', 'extends', 'implements', 'with', 'factory', 'const', 'super', 'this'):
                continue
            if field_name in seen_names:
                continue
            if field_type[0].isupper() or field_type in valid_types or field_type.startswith(('List', 'Map')):
                fields.append((field_type, field_name, match.group(2) == '?'))
                seen_names.add(field_name)

        return fields
    
    @staticmethod
    def to_camel_case(snake_str: str) -> str:
        """Convert snake_case to CamelCase"""
        components = snake_str.split('_')
        return ''.join(x.capitalize() for x in components)
    
    @staticmethod
    def to_pascal_case(snake_str: str) -> str:
        """Convert snake_case to PascalCase (same as CamelCase)"""
        return FileUtils.to_camel_case(snake_str)
    
    @staticmethod
    def to_lower_camel_case(snake_str: str) -> str:
        """Convert snake_case to lowerCamelCase (first word lowercase, rest capitalized)
        
        Examples:
            'user_profile' -> 'userProfile'
            'test_generator' -> 'testGenerator'
            'blog_post' -> 'blogPost'
        """
        components = snake_str.split('_')
        if not components:
            return snake_str
        # First component stays lowercase, rest are capitalized
        return components[0].lower() + ''.join(x.capitalize() for x in components[1:])
    
    @staticmethod
    def create_feature_structure(feature_path: Path):
        """Create the clean architecture folder structure"""
        folders = [
            "data/datasources",
            "data/models",
            "data/repositories",
            "domain/entities",
            "domain/repositories",
            "domain/usecases",
            "presentation/screens",
            "presentation/widgets",
            "providers",
        ]
        
        for folder in folders:
            folder_path = feature_path / folder
            folder_path.mkdir(parents=True, exist_ok=True)
    
    @staticmethod
    def create_test_structure(test_path: Path):
        """Create test folder structure"""
        folders = [
            "data/datasources",
            "data/models",
            "data/repositories",
            "domain/usecases",
            "presentation",
        ]
        
        for folder in folders:
            folder_path = test_path / folder
            folder_path.mkdir(parents=True, exist_ok=True)
    
    @staticmethod
    def write_file(file_path: Path, content: str):
        """Write content to file"""
        file_path.parent.mkdir(parents=True, exist_ok=True)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    @staticmethod
    def generate_structure_preview(
        feature_name: str,
        use_freezed: bool = True,
        use_retrofit: bool = False,
        generate_tests: bool = False,
        sub_classes: Optional[Dict] = None,
    ) -> str:
        """Generate a preview of the folder structure"""
        sub_classes = sub_classes or {}

        structure = f"""lib/features/{feature_name}/
├── data/
│   ├── datasources/
│   │   ├── {feature_name}_remote_data_source.dart
│   │   └── {feature_name}_local_data_source.dart
│   ├── models/
│   │   ├── {feature_name}_model.dart"""
        
        if use_freezed:
            structure += f"""
│   │   ├── {feature_name}_model.freezed.dart
│   │   └── {feature_name}_model.g.dart"""

        # Sub-class model files
        for sc_class_name in sub_classes:
            sc_feat = FileUtils.pascal_to_snake_case(sc_class_name)
            structure += f"""
│   │   ├── {sc_feat}_model.dart"""
            if use_freezed:
                structure += f"""
│   │   ├── {sc_feat}_model.freezed.dart
│   │   └── {sc_feat}_model.g.dart"""

        structure += f"""
│   └── repositories/
│       └── {feature_name}_repository_impl.dart
├── domain/
│   ├── entities/
│   │   └── {feature_name}.dart"""

        if use_freezed:
            structure += f"""
│   │   └── {feature_name}.freezed.dart"""

        # Sub-class entity files
        for sc_class_name in sub_classes:
            sc_feat = FileUtils.pascal_to_snake_case(sc_class_name)
            structure += f"""
│   │   └── {sc_feat}.dart"""
            if use_freezed:
                structure += f"""
│   │   └── {sc_feat}.freezed.dart"""

        structure += f"""
│   ├── repositories/
│   │   └── {feature_name}_repository.dart
│   └── usecases/
│       └── get_{feature_name}.dart
├── presentation/
│   ├── screens/
│   │   └── {feature_name}_screen.dart
│   └── widgets/
│       └── (custom widgets)
└── providers/
    └── {feature_name}_providers.dart"""
        
        if generate_tests:
            structure += f"""

test/features/{feature_name}/
├── data/
│   ├── datasources/
│   ├── models/
│   └── repositories/
├── domain/
│   └── usecases/
└── presentation/
"""

        # Summary line
        total_entities = 1 + len(sub_classes)
        structure += f"\n\n📊 {total_entities} entity/model set(s) will be generated"
        if sub_classes:
            structure += " (primary: " + feature_name + ", sub: " + ", ".join(
                FileUtils.pascal_to_snake_case(n) for n in sub_classes
            ) + ")"

        return structure
