"""
test_generator.py
Generates unit test stubs for each layer of the clean-architecture feature.
"""
from typing import List, Tuple, Optional


def _sample_dart_value(dart_type: str, nullable: bool) -> str:
    """Return a minimal valid Dart literal for a given type."""
    if nullable:
        return "null"
    t = dart_type.strip()
    if t == "String":
        return "'test_value'"
    if t in ("int",):
        return "0"
    if t == "double":
        return "0.0"
    if t == "bool":
        return "false"
    if t == "DateTime":
        return "DateTime(2024, 1, 1)"
    if t.startswith("List<"):
        return "const []"
    if t.startswith("Map<"):
        return "const {}"
    # custom class — construct with const empty map placeholder
    return f"{t}()"


def _sample_json_value(dart_type: str, nullable: bool):
    """Return a minimal JSON-serialisable Python value for a given Dart type."""
    if nullable:
        return None
    t = dart_type.strip()
    if t == "String":
        return "'test_value'"
    if t == "int":
        return "0"
    if t == "double":
        return "0.0"
    if t == "bool":
        return "false"
    if t == "DateTime":
        return "'2024-01-01T00:00:00.000Z'"
    if t.startswith("List<"):
        return "const []"
    if t.startswith("Map<"):
        return "const <String, dynamic>{}"
    # nested object represented as an empty map in JSON
    return "const <String, dynamic>{}"


def _pascal(snake: str) -> str:
    return "".join(w.capitalize() for w in snake.split("_"))


class TestGenerator:
    """
    Generates four test files per feature:
      • domain/{snake}_entity_test.dart
      • data/{snake}_model_test.dart
      • data/{snake}_repository_impl_test.dart
      • domain/get_{snake}_usecase_test.dart
    And one shared fixture helper:
      • helpers/{snake}_fixture.dart
    """

    def __init__(
        self,
        feature_name: str,
        fields: List[Tuple],
        sub_class_names: Optional[List[str]] = None,
    ):
        self.feature_name = feature_name          # snake_case, e.g. "user_profile"
        self.pascal_name  = _pascal(feature_name) # PascalCase, e.g. "UserProfile"
        self.fields       = fields                # list of (type, name, nullable)
        self.sub_class_names = sub_class_names or []

    # ──────────────────────────────────────────────────────────────────────
    # Entity test
    # ──────────────────────────────────────────────────────────────────────

    def generate_entity_test(self) -> str:
        fn  = self.feature_name
        pn  = self.pascal_name

        field_args = "\n".join(
            f"        {name}: {_sample_dart_value(ftype, nullable)},"
            for ftype, name, nullable in self.fields
        )

        first_field = self.fields[0] if self.fields else None
        copyWith_test = ""
        if first_field:
            ftype, fname, fnullable = first_field
            new_val = _sample_dart_value(ftype, False)  # non-null for copyWith
            copyWith_test = f"""
    test('copyWith should return entity with updated {fname}', () {{
      final updated = entity.copyWith({fname}: {new_val});
      expect(updated.{fname}, {new_val});
    }});"""

        return f"""import 'package:flutter_test/flutter_test.dart';
import 'package:your_app/features/{fn}/domain/entities/{fn}.dart';

void main() {{
  group('{pn} entity', () {{
    late {pn} entity;

    setUp(() {{
      entity = {pn}(
{field_args}
      );
    }});

    test('should create a valid {pn}', () {{
{chr(10).join(f"      expect(entity.{name}, {_sample_dart_value(ftype, nullable)});" for ftype, name, nullable in self.fields)}
    }});
{copyWith_test}
  }});
}}
"""

    # ──────────────────────────────────────────────────────────────────────
    # Model test
    # ──────────────────────────────────────────────────────────────────────

    def generate_model_test(self) -> str:
        fn  = self.feature_name
        pn  = self.pascal_name

        json_entries = "\n".join(
            f"      '{name}': {_sample_json_value(ftype, nullable)},"
            for ftype, name, nullable in self.fields
        )
        model_args = "\n".join(
            f"      {name}: {_sample_dart_value(ftype, nullable)},"
            for ftype, name, nullable in self.fields
        )

        return f"""import 'package:flutter_test/flutter_test.dart';
import 'package:your_app/features/{fn}/data/models/{fn}_model.dart';
import 'package:your_app/features/{fn}/domain/entities/{fn}.dart';

void main() {{
  group('{pn}Model', () {{
    const tJson = <String, dynamic>{{
{json_entries}
    }};

    final t{pn}Model = {pn}Model(
{model_args}
    );

    test('fromJson should return a valid model', () {{
      final result = {pn}Model.fromJson(tJson);
      expect(result, isNotNull);
    }});

    test('toJson should return the correct map', () {{
      final result = t{pn}Model.toJson();
      expect(result, isA<Map<String, dynamic>>());
    }});

    test('toEntity should return a valid {pn}', () {{
      final result = t{pn}Model.toEntity();
      expect(result, isA<{pn}>());
    }});

    test('fromEntity should return a valid {pn}Model', () {{
      final entity = t{pn}Model.toEntity();
      final result = {pn}Model.fromEntity(entity);
      expect(result, isA<{pn}Model>());
    }});
  }});
}}
"""

    # ──────────────────────────────────────────────────────────────────────
    # Repository implementation test
    # ──────────────────────────────────────────────────────────────────────

    def generate_repository_test(self) -> str:
        fn  = self.feature_name
        pn  = self.pascal_name

        return f"""import 'package:flutter_test/flutter_test.dart';
import 'package:mocktail/mocktail.dart';
import 'package:dartz/dartz.dart';
import 'package:your_app/features/{fn}/data/datasources/{fn}_remote_data_source.dart';
import 'package:your_app/features/{fn}/data/repositories/{fn}_repository_impl.dart';
import 'package:your_app/features/{fn}/domain/entities/{fn}.dart';

// ── Mocks ────────────────────────────────────────────────────────────────
class Mock{pn}RemoteDataSource extends Mock
    implements {pn}RemoteDataSource {{}}

void main() {{
  late Mock{pn}RemoteDataSource mockRemoteDataSource;
  late {pn}RepositoryImpl repository;

  setUp(() {{
    mockRemoteDataSource = Mock{pn}RemoteDataSource();
    repository = {pn}RepositoryImpl(
      remoteDataSource: mockRemoteDataSource,
    );
  }});

  group('{pn}RepositoryImpl', () {{
    test('get{pn} — should return Right({pn}) on success', () async {{
      // TODO: Arrange — stub mockRemoteDataSource.get{pn}() to return a model
      // when(() => mockRemoteDataSource.get{pn}()).thenAnswer((_) async => t{pn}Model);

      // TODO: Act
      // final result = await repository.get{pn}();

      // TODO: Assert
      // expect(result, equals(Right(t{pn})));
      expect(true, isTrue); // replace with real assertions
    }});

    test('get{pn} — should return Left(Failure) on error', () async {{
      // TODO: Arrange — stub mockRemoteDataSource.get{pn}() to throw
      // when(() => mockRemoteDataSource.get{pn}()).thenThrow(ServerException());

      // TODO: Act & Assert
      expect(true, isTrue); // replace with real assertions
    }});
  }});
}}
"""

    # ──────────────────────────────────────────────────────────────────────
    # UseCase test
    # ──────────────────────────────────────────────────────────────────────

    def generate_usecase_test(self) -> str:
        fn  = self.feature_name
        pn  = self.pascal_name

        return f"""import 'package:flutter_test/flutter_test.dart';
import 'package:mocktail/mocktail.dart';
import 'package:dartz/dartz.dart';
import 'package:your_app/features/{fn}/domain/repositories/{fn}_repository.dart';
import 'package:your_app/features/{fn}/domain/usecases/get_{fn}.dart';
import 'package:your_app/features/{fn}/domain/entities/{fn}.dart';

// ── Mock ─────────────────────────────────────────────────────────────────
class Mock{pn}Repository extends Mock implements {pn}Repository {{}}

void main() {{
  late Mock{pn}Repository mockRepository;
  late Get{pn} useCase;

  setUp(() {{
    mockRepository = Mock{pn}Repository();
    useCase = Get{pn}(mockRepository);
  }});

  group('Get{pn} UseCase', () {{
    test('should return data from repository', () async {{
      // TODO: Arrange — stub mockRepository.get{pn}() to return Right(t{pn})
      // when(() => mockRepository.get{pn}()).thenAnswer((_) async => Right(t{pn}));

      // TODO: Act
      // final result = await useCase(NoParams());

      // TODO: Assert
      // expect(result, equals(Right(t{pn})));
      expect(true, isTrue); // replace with real assertions
    }});
  }});
}}
"""

    # ──────────────────────────────────────────────────────────────────────
    # Shared fixture helper
    # ──────────────────────────────────────────────────────────────────────

    def generate_fixture(self) -> str:
        fn  = self.feature_name
        pn  = self.pascal_name

        json_entries = "\n".join(
            f"  '{name}': {_sample_json_value(ftype, nullable)},"
            for ftype, name, nullable in self.fields
        )
        model_args = "\n".join(
            f"  {name}: {_sample_dart_value(ftype, nullable)},"
            for ftype, name, nullable in self.fields
        )

        return f"""// ignore_for_file: prefer_const_constructors
import 'package:your_app/features/{fn}/data/models/{fn}_model.dart';
import 'package:your_app/features/{fn}/domain/entities/{fn}.dart';

// ── JSON fixture ─────────────────────────────────────────────────────────
const t{pn}Json = <String, dynamic>{{
{json_entries}
}};

// ── Model fixture ────────────────────────────────────────────────────────
final t{pn}Model = {pn}Model(
{model_args}
);

// ── Entity fixture ───────────────────────────────────────────────────────
final t{pn} = t{pn}Model.toEntity();
"""
