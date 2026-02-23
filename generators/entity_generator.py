"""
Entity Generator
Generates domain entity classes
"""

import re
from typing import Dict, List, Optional, Tuple
from utils.file_utils import FileUtils


# Dart primitive / core types that don't need an import
_PRIMITIVE_TYPES = {
    'String', 'int', 'double', 'bool', 'DateTime',
    'dynamic', 'Object', 'num', 'void',
    'List', 'Map', 'Set', 'Iterable',
}


def _inner_custom_type(field_type: str, known_custom: set) -> Optional[str]:
    """Return the custom class name inside a type, or None if it's all primitive.

    Examples:
        'List<Member>'  -> 'Member'  (if 'Member' is a known custom type)
        'Member'        -> 'Member'
        'List<String>'  -> None
        'String'        -> None
    """
    inner = re.sub(r'^(?:List|Set|Iterable)<(.+)>$', r'\1', field_type.strip())
    inner = inner.strip().rstrip('?')
    if inner in known_custom:
        return inner
    return None


class EntityGenerator:
    """Generates entity code"""

    def __init__(
        self,
        feature_name: str,
        fields: List[Tuple[str, str, bool]],
        use_freezed: bool = True,
        sub_class_names: Optional[List[str]] = None,
    ):
        self.feature_name = feature_name
        self.fields = fields
        self.use_freezed = use_freezed
        self.class_name = FileUtils.to_pascal_case(feature_name)
        self.sub_class_names: set = set(sub_class_names or [])

    # ──────────────────────────────────────────────────────────────────────────
    # Public API
    # ──────────────────────────────────────────────────────────────────────────

    def generate(self) -> str:
        """Generate entity code"""
        if self.use_freezed:
            return self._generate_freezed()
        else:
            return self._generate_plain()

    # ──────────────────────────────────────────────────────────────────────────
    # Helpers
    # ──────────────────────────────────────────────────────────────────────────

    def _custom_type_imports(self) -> List[str]:
        """Build import lines for any custom sub-class types referenced in fields."""
        imports: List[str] = []
        seen: set = set()
        for field_type, _, _ in self.fields:
            custom = _inner_custom_type(field_type, self.sub_class_names)
            if custom and custom not in seen:
                sub_feature = FileUtils.pascal_to_snake_case(custom)
                imports.append(f"import '{sub_feature}.dart';")
                seen.add(custom)
        return imports

    # ──────────────────────────────────────────────────────────────────────────
    # Generators
    # ──────────────────────────────────────────────────────────────────────────

    def _generate_freezed(self) -> str:
        """Generate freezed entity"""
        lines = ["import 'package:freezed_annotation/freezed_annotation.dart';"]

        for imp in self._custom_type_imports():
            lines.append(imp)

        lines.append(f"\npart '{self.feature_name}.freezed.dart';")
        lines.append("")
        lines.append(f"/// {self.class_name} entity - Pure domain model")
        lines.append("///")
        lines.append(f"/// Represents the core business object for {self.feature_name}")
        lines.append("@freezed")
        lines.append(f"class {self.class_name} with _${self.class_name} {{")
        lines.append(f"  const factory {self.class_name}({{")

        for field_type, field_name, nullable in self.fields:
            nullable_marker = "?" if nullable else ""
            required = "" if nullable else "required "
            lines.append(f"    {required}{field_type}{nullable_marker} {field_name},")

        lines.append(f"  }}) = _{self.class_name};")
        lines.append("}")
        lines.append("")

        return "\n".join(lines)

    def _generate_plain(self) -> str:
        """Generate plain entity class"""
        lines: List[str] = []

        for imp in self._custom_type_imports():
            lines.append(imp)
        if lines:
            lines.append("")

        lines.append(f"/// {self.class_name} entity - Pure domain model")
        lines.append("///")
        lines.append(f"/// Represents the core business object for {self.feature_name}")
        lines.append(f"class {self.class_name} {{")
        lines.append(f"  const {self.class_name}({{")

        for field_type, field_name, nullable in self.fields:
            required = "" if nullable else "required "
            lines.append(f"    {required}this.{field_name},")

        lines.append("  });\n")

        for field_type, field_name, nullable in self.fields:
            nullable_marker = "?" if nullable else ""
            lines.append(f"  final {field_type}{nullable_marker} {field_name};")

        lines.append("}")
        lines.append("")

        return "\n".join(lines)
