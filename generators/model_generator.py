"""
Model Generator
Generates data model classes with JSON serialization
"""

import re
from typing import List, Optional, Tuple
from utils.file_utils import FileUtils


def _strip_generic(type_str: str) -> str:
    """Return the base type name without generic parameters, e.g. 'List<Member>' -> 'List'."""
    return re.sub(r'<.+>$', '', type_str.strip())


def _inner_type(type_str: str) -> Optional[str]:
    """Return the inner type of a List/Set, e.g. 'List<Member>' -> 'Member'. None otherwise."""
    m = re.match(r'^(?:List|Set|Iterable)<(.+)>$', type_str.strip())
    return m.group(1).strip().rstrip('?') if m else None


class ModelGenerator:
    """Generates model code"""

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
        self.class_name = FileUtils.to_pascal_case(feature_name) + "Model"
        self.entity_class = FileUtils.to_pascal_case(feature_name)
        # Custom class names that need their own *Model import
        self.sub_class_names: set = set(sub_class_names or [])

    # ──────────────────────────────────────────────────────────────────────────
    # Helpers
    # ──────────────────────────────────────────────────────────────────────────

    def _is_custom(self, type_str: str) -> bool:
        """True when type_str references one of the known sub-classes."""
        inner = _inner_type(type_str) or type_str.strip().rstrip('?')
        return inner in self.sub_class_names

    def _custom_sub_model_imports(self) -> List[str]:
        """Import lines for sub-class models (e.g. member_model.dart)."""
        imports: List[str] = []
        seen: set = set()
        for field_type, _, _ in self.fields:
            inner = _inner_type(field_type) or field_type.strip().rstrip('?')
            if inner in self.sub_class_names and inner not in seen:
                sub_feature = FileUtils.pascal_to_snake_case(inner)
                imports.append(f"import '{sub_feature}_model.dart';")
                seen.add(inner)
        return imports

    def _from_json_field(self, field_type: str, field_name: str, nullable: bool) -> str:
        """Return the fromJson expression for a single field."""
        json_key = self._to_snake_case(field_name)
        null_op = '?' if nullable else ''

        inner = _inner_type(field_type)
        base = field_type.strip().rstrip('?')

        if inner:
            # List / Set of something
            inner_clean = inner.rstrip('?')
            if inner_clean in self.sub_class_names:
                # List<MemberModel>
                sub_model = inner_clean + "Model"
                return (
                    f"      {field_name}: (json['{json_key}'] as List<dynamic>){null_op}"
                    f".map((e) => {sub_model}.fromJson(e as Map<String, dynamic>)).toList(),"
                )
            elif inner_clean == 'String':
                return f"      {field_name}: (json['{json_key}'] as List<dynamic>){null_op}.cast<String>().toList(),"
            elif inner_clean == 'int':
                return f"      {field_name}: (json['{json_key}'] as List<dynamic>){null_op}.cast<int>().toList(),"
            elif inner_clean == 'double':
                return f"      {field_name}: (json['{json_key}'] as List<dynamic>){null_op}.cast<double>().toList(),"
            else:
                return (
                    f"      {field_name}: (json['{json_key}'] as List<dynamic>){null_op}"
                    f".cast<{inner_clean}>().toList(),"
                )
        elif base in self.sub_class_names:
            # Nested custom object
            sub_model = base + "Model"
            if nullable:
                return (
                    f"      {field_name}: json['{json_key}'] != null\n"
                    f"          ? {sub_model}.fromJson(json['{json_key}'] as Map<String, dynamic>)\n"
                    f"          : null,"
                )
            return (
                f"      {field_name}: {sub_model}"
                f".fromJson(json['{json_key}'] as Map<String, dynamic>),"
            )
        elif base == 'DateTime':
            if nullable:
                return (
                    f"      {field_name}: json['{json_key}'] != null\n"
                    f"          ? DateTime.parse(json['{json_key}'] as String)\n"
                    f"          : null,"
                )
            return f"      {field_name}: DateTime.parse(json['{json_key}'] as String),"
        else:
            null_cast = '' if nullable else f' as {base}'
            return f"      {field_name}: json['{json_key}']{null_cast},"

    def _to_json_field(self, field_type: str, field_name: str, nullable: bool = False) -> str:
        """Return the toJson expression for a single field."""
        json_key = self._to_snake_case(field_name)
        inner = _inner_type(field_type)
        base = field_type.strip().rstrip('?')
        null_op = '?' if nullable else ''

        if inner and (inner.rstrip('?') in self.sub_class_names):
            if nullable:
                return f"      '{json_key}': {field_name}?.map((e) => e.toJson()).toList(),"
            return f"      '{json_key}': {field_name}.map((e) => e.toJson()).toList(),"
        elif base in self.sub_class_names:
            return f"      '{json_key}': {field_name}{null_op}.toJson(),"
        elif base == 'DateTime':
            return f"      '{json_key}': {field_name}{null_op}.toIso8601String(),"
        else:
            return f"      '{json_key}': {field_name},"

    def _to_entity_field(self, field_type: str, field_name: str, nullable: bool) -> str:
        """Return the entity mapping expression for a single field."""
        inner = _inner_type(field_type)
        base = field_type.strip().rstrip('?')

        if inner and (inner.rstrip('?') in self.sub_class_names):
            null_op = '?' if nullable else ''
            return f"      {field_name}: {field_name}{null_op}.map((e) => e.toEntity()).toList(),"
        elif base in self.sub_class_names:
            null_op = '?' if nullable else ''
            return f"      {field_name}: {field_name}{null_op}.toEntity(),"
        else:
            return f"      {field_name}: {field_name},"

    def _entity_type(self, field_type: str) -> str:
        """Convert a model field type to the corresponding entity type."""
        inner = _inner_type(field_type)
        base = field_type.strip().rstrip('?')
        nullable_sfx = '?' if field_type.strip().endswith('?') else ''

        if inner and (inner.rstrip('?') in self.sub_class_names):
            entity_inner = inner.rstrip('?')
            return f"List<{entity_inner}>{nullable_sfx}"
        elif base in self.sub_class_names:
            return f"{base}{nullable_sfx}"
        return field_type

    # ──────────────────────────────────────────────────────────────────────────
    # Public API
    # ──────────────────────────────────────────────────────────────────────────

    def generate(self) -> str:
        """Generate model code"""
        if self.use_freezed:
            return self._generate_freezed()
        else:
            return self._generate_plain()

    # ──────────────────────────────────────────────────────────────────────────
    # Freezed variant
    # ──────────────────────────────────────────────────────────────────────────

    def _generate_freezed(self) -> str:
        code = "import 'package:freezed_annotation/freezed_annotation.dart';\n"
        code += f"import '../../../domain/entities/{self.feature_name}.dart';\n"

        # Sub-class model imports (for nested custom types)
        for imp in self._custom_sub_model_imports():
            code += imp + "\n"

        code += f"\npart '{self.feature_name}_model.freezed.dart';\n"
        code += f"part '{self.feature_name}_model.g.dart';\n\n"
        code += f"/// {self.class_name} - Data Transfer Object (DTO)\n"
        code += f"///\n"
        code += f"/// Handles JSON serialization and mapping to domain entity\n"
        code += "@freezed\n"
        code += f"class {self.class_name} with _${self.class_name} {{\n"
        code += f"  const factory {self.class_name}({{\n"

        for field_type, field_name, nullable in self.fields:
            nullable_marker = "?" if nullable else ""
            required = "" if nullable else "required "
            model_type = self._freezed_model_type(field_type)
            if field_type == "DateTime":
                snake = self._to_snake_case(field_name)
                code += f"    @JsonKey(name: '{snake}') {required}{model_type}{nullable_marker} {field_name},\n"
            else:
                code += f"    {required}{model_type}{nullable_marker} {field_name},\n"

        code += f"  }}) = _{self.class_name};\n\n"
        code += f"  const {self.class_name}._();\n\n"

        # fromJson
        code += f"  factory {self.class_name}.fromJson(Map<String, dynamic> json) =>\n"
        code += f"      _${self.class_name}FromJson(json);\n\n"

        # fromEntity
        code += f"  factory {self.class_name}.fromEntity({self.entity_class} entity) {{\n"
        code += f"    return {self.class_name}(\n"
        for field_type, field_name, nullable in self.fields:
            inner = _inner_type(field_type)
            base = field_type.strip().rstrip('?')
            if inner and inner.rstrip('?') in self.sub_class_names:
                sub_model = inner.rstrip('?') + "Model"
                null_op = '?' if nullable else ''
                code += f"      {field_name}: entity.{field_name}{null_op}.map({sub_model}.fromEntity).toList(),\n"
            elif base in self.sub_class_names:
                sub_model = base + "Model"
                null_op = '?' if nullable else ''
                code += f"      {field_name}: entity.{field_name} != null ? {sub_model}.fromEntity(entity.{field_name}!) : null,\n" if nullable else f"      {field_name}: {sub_model}.fromEntity(entity.{field_name}),\n"
            else:
                code += f"      {field_name}: entity.{field_name},\n"
        code += "    );\n"
        code += "  }\n\n"

        # toEntity
        code += f"  {self.entity_class} toEntity() {{\n"
        code += f"    return {self.entity_class}(\n"
        for field_type, field_name, nullable in self.fields:
            code += "    " + self._to_entity_field(field_type, field_name, nullable) + "\n"
        code += "    );\n"
        code += "  }\n"
        code += "}\n"

        return code

    def _freezed_model_type(self, field_type: str) -> str:
        """Convert entity field type to model field type for freezed (sub-model names)."""
        inner = _inner_type(field_type)
        base = field_type.strip().rstrip('?')
        nullable_sfx = '?' if field_type.strip().endswith('?') else ''

        if inner and inner.rstrip('?') in self.sub_class_names:
            model_inner = inner.rstrip('?') + "Model"
            return f"List<{model_inner}>"
        elif base in self.sub_class_names:
            return f"{base}Model{nullable_sfx}"
        return field_type

    # ──────────────────────────────────────────────────────────────────────────
    # Plain variant
    # ──────────────────────────────────────────────────────────────────────────

    def _generate_plain(self) -> str:
        code = f"import '../../../domain/entities/{self.feature_name}.dart';\n"
        for imp in self._custom_sub_model_imports():
            code += imp + "\n"
        code += "\n"

        code += f"/// {self.class_name} - Data Transfer Object (DTO)\n"
        code += f"class {self.class_name} {{\n"

        # Constructor
        code += f"  const {self.class_name}({{\n"
        for field_type, field_name, nullable in self.fields:
            required = "" if nullable else "required "
            model_field_type = self._plain_model_type(field_type, nullable)
            code += f"    {required}this.{field_name},\n"
        code += "  });\n\n"

        # Fields (use sub-model types)
        for field_type, field_name, nullable in self.fields:
            nullable_marker = "?" if nullable else ""
            model_type = self._plain_model_type(field_type, nullable)
            code += f"  final {model_type} {field_name};\n"

        code += "\n"

        # fromJson
        code += f"  factory {self.class_name}.fromJson(Map<String, dynamic> json) {{\n"
        code += f"    return {self.class_name}(\n"
        for field_type, field_name, nullable in self.fields:
            plain_type = self._plain_model_type(field_type, nullable)
            code += self._from_json_field_plain(field_type, field_name, nullable) + "\n"
        code += "    );\n"
        code += "  }\n\n"

        # toJson
        code += "  Map<String, dynamic> toJson() {\n"
        code += "    return {\n"
        for field_type, field_name, nullable in self.fields:
            code += "  " + self._to_json_field(field_type, field_name, nullable) + "\n"
        code += "    };\n"
        code += "  }\n\n"

        # fromEntity
        code += f"  factory {self.class_name}.fromEntity({self.entity_class} entity) {{\n"
        code += f"    return {self.class_name}(\n"
        for field_type, field_name, nullable in self.fields:
            inner = _inner_type(field_type)
            base = field_type.strip().rstrip('?')
            if inner and inner.rstrip('?') in self.sub_class_names:
                sub_model = inner.rstrip('?') + "Model"
                null_op = '?' if nullable else ''
                code += f"      {field_name}: entity.{field_name}{null_op}.map({sub_model}.fromEntity).toList(),\n"
            elif base in self.sub_class_names:
                sub_model = base + "Model"
                if nullable:
                    code += f"      {field_name}: entity.{field_name} != null ? {sub_model}.fromEntity(entity.{field_name}!) : null,\n"
                else:
                    code += f"      {field_name}: {sub_model}.fromEntity(entity.{field_name}),\n"
            else:
                code += f"      {field_name}: entity.{field_name},\n"
        code += "    );\n"
        code += "  }\n\n"

        # toEntity
        code += f"  {self.entity_class} toEntity() {{\n"
        code += f"    return {self.entity_class}(\n"
        for field_type, field_name, nullable in self.fields:
            # Convert sub-models back to entities
            inner = _inner_type(field_type)
            base = field_type.strip().rstrip('?')
            if inner and inner.rstrip('?') in self.sub_class_names:
                null_op = '?' if nullable else ''
                code += f"      {field_name}: {field_name}{null_op}.map((e) => e.toEntity()).toList(),\n"
            elif base in self.sub_class_names:
                null_op = '?' if nullable else ''
                code += f"      {field_name}: {field_name}{null_op}.toEntity(),\n"
            else:
                code += f"      {field_name}: {field_name},\n"
        code += "    );\n"
        code += "  }\n"
        code += "}\n"

        return code

    def _plain_model_type(self, field_type: str, nullable: bool) -> str:
        """Return the model-layer type (using *Model suffix for sub-classes)."""
        inner = _inner_type(field_type)
        base = field_type.strip().rstrip('?')
        nullable_sfx = '?' if nullable else ''

        if inner and inner.rstrip('?') in self.sub_class_names:
            model_inner = inner.rstrip('?') + "Model"
            return f"List<{model_inner}>{nullable_sfx}"
        elif base in self.sub_class_names:
            return f"{base}Model{nullable_sfx}"
        return field_type.rstrip('?') + nullable_sfx

    def _from_json_field_plain(self, field_type: str, field_name: str, nullable: bool) -> str:
        """fromJson expression for the plain (non-freezed) variant.

        We deliberately pass the *original* field_type (not the model type) to
        _from_json_field so that sub-class detection works correctly.
        """
        return self._from_json_field(field_type, field_name, nullable)

    def _to_snake_case(self, camel_str: str) -> str:
        """Convert camelCase to snake_case"""
        import re as _re
        return _re.sub(r'(?<!^)(?=[A-Z])', '_', camel_str).lower()
