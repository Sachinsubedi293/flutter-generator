"""
Repository Generator
Generates repository interface and implementation
"""

from utils.file_utils import FileUtils


class RepositoryGenerator:
    """Generates repository code"""
    
    def __init__(self, feature_name: str, use_dartz: bool = True, is_impl: bool = False):
        self.feature_name = feature_name
        self.use_dartz = use_dartz
        self.is_impl = is_impl
        self.class_name = FileUtils.to_pascal_case(feature_name) + "Repository"
        self.entity_class = FileUtils.to_pascal_case(feature_name)
    
    def generate(self, is_impl: bool = False) -> str:
        """Generate repository code"""
        if is_impl:
            return self._generate_implementation()
        else:
            return self._generate_interface()
    
    def _generate_interface(self) -> str:
        """Generate repository interface"""
        code = ""
        
        if self.use_dartz:
            code += "import 'package:dartz/dartz.dart';\n"
        
        code += f"import '../entities/{self.feature_name}.dart';\n\n"
        
        code += f"/// Repository interface for {self.feature_name}\n"
        code += f"///\n"
        code += f"/// Defines the contract for data operations\n"
        code += f"abstract class I{self.class_name} {{\n"
        
        if self.use_dartz:
            code += f"  /// Get all {self.feature_name}s\n"
            code += f"  Future<Either<Exception, List<{self.entity_class}>>> getAll();\n\n"
            code += f"  /// Get {self.feature_name} by ID\n"
            code += f"  Future<Either<Exception, {self.entity_class}>> getById(String id);\n\n"
            code += f"  /// Create new {self.feature_name}\n"
            code += f"  Future<Either<Exception, {self.entity_class}>> create({self.entity_class} {self.feature_name});\n\n"
            code += f"  /// Update existing {self.feature_name}\n"
            code += f"  Future<Either<Exception, {self.entity_class}>> update(String id, {self.entity_class} {self.feature_name});\n\n"
            code += f"  /// Delete {self.feature_name}\n"
            code += f"  Future<Either<Exception, Unit>> delete(String id);\n"
        else:
            code += f"  Future<List<{self.entity_class}>> getAll();\n"
            code += f"  Future<{self.entity_class}> getById(String id);\n"
            code += f"  Future<{self.entity_class}> create({self.entity_class} {self.feature_name});\n"
            code += f"  Future<{self.entity_class}> update(String id, {self.entity_class} {self.feature_name});\n"
            code += f"  Future<void> delete(String id);\n"
        
        code += "}\n"
        
        return code
    
    def _generate_implementation(self) -> str:
        """Generate repository implementation"""
        code = ""
        
        if self.use_dartz:
            code += "import 'package:dartz/dartz.dart';\n"
        
        code += f"import '../../domain/entities/{self.feature_name}.dart';\n"
        code += f"import '../../domain/repositories/{self.feature_name}_repository.dart';\n"
        code += f"import '../datasources/{self.feature_name}_remote_data_source.dart';\n"
        code += f"import '../datasources/{self.feature_name}_local_data_source.dart';\n"
        code += f"import '../models/{self.feature_name}_model.dart';\n\n"
        
        impl_class = self.class_name + "Impl"
        
        code += f"/// Implementation of {self.class_name}\n"
        code += f"///\n"
        code += f"/// Coordinates between remote and local data sources\n"
        code += f"class {impl_class} implements I{self.class_name} {{\n"
        code += f"  {impl_class}(this._remoteDataSource, this._localDataSource);\n\n"
        code += f"  final I{FileUtils.to_pascal_case(self.feature_name)}RemoteDataSource _remoteDataSource;\n"
        code += f"  final I{FileUtils.to_pascal_case(self.feature_name)}LocalDataSource _localDataSource;\n\n"
        
        if self.use_dartz:
            # Get all
            code += "  @override\n"
            code += f"  Future<Either<Exception, List<{self.entity_class}>>> getAll() async {{\n"
            code += "    try {\n"
            code += "      // Try to get from cache first\n"
            code += "      final cachedData = await _localDataSource.getAll();\n"
            code += "      if (cachedData.isNotEmpty) {\n"
            code += "        return right(cachedData.map((model) => model.toEntity()).toList());\n"
            code += "      }\n\n"
            code += "      // Fetch from remote\n"
            code += "      final models = await _remoteDataSource.getAll();\n"
            code += "      await _localDataSource.cacheAll(models);\n"
            code += "      return right(models.map((model) => model.toEntity()).toList());\n"
            code += "    } catch (e) {\n"
            code += "      return left(Exception(e.toString()));\n"
            code += "    }\n"
            code += "  }\n\n"
            
            # Get by ID
            code += "  @override\n"
            code += f"  Future<Either<Exception, {self.entity_class}>> getById(String id) async {{\n"
            code += "    try {\n"
            code += "      final model = await _remoteDataSource.getById(id);\n"
            code += "      return right(model.toEntity());\n"
            code += "    } catch (e) {\n"
            code += "      return left(Exception(e.toString()));\n"
            code += "    }\n"
            code += "  }\n\n"
            
            # Create
            code += "  @override\n"
            code += f"  Future<Either<Exception, {self.entity_class}>> create({self.entity_class} {self.feature_name}) async {{\n"
            code += "    try {\n"
            code += f"      final model = {FileUtils.to_pascal_case(self.feature_name)}Model.fromEntity({self.feature_name});\n"
            code += "      final created = await _remoteDataSource.create(model);\n"
            code += "      return right(created.toEntity());\n"
            code += "    } catch (e) {\n"
            code += "      return left(Exception(e.toString()));\n"
            code += "    }\n"
            code += "  }\n\n"
            
            # Update
            code += "  @override\n"
            code += f"  Future<Either<Exception, {self.entity_class}>> update(String id, {self.entity_class} {self.feature_name}) async {{\n"
            code += "    try {\n"
            code += f"      final model = {FileUtils.to_pascal_case(self.feature_name)}Model.fromEntity({self.feature_name});\n"
            code += "      final updated = await _remoteDataSource.update(id, model);\n"
            code += "      return right(updated.toEntity());\n"
            code += "    } catch (e) {\n"
            code += "      return left(Exception(e.toString()));\n"
            code += "    }\n"
            code += "  }\n\n"
            
            # Delete
            code += "  @override\n"
            code += "  Future<Either<Exception, Unit>> delete(String id) async {\n"
            code += "    try {\n"
            code += "      await _remoteDataSource.delete(id);\n"
            code += "      return right(unit);\n"
            code += "    } catch (e) {\n"
            code += "      return left(Exception(e.toString()));\n"
            code += "    }\n"
            code += "  }\n"
        else:
            code += "  @override\n"
            code += f"  Future<List<{self.entity_class}>> getAll() async {{\n"
            code += "    final models = await _remoteDataSource.getAll();\n"
            code += "    return models.map((model) => model.toEntity()).toList();\n"
            code += "  }\n\n"
            
            code += "  @override\n"
            code += f"  Future<{self.entity_class}> getById(String id) async {{\n"
            code += "    final model = await _remoteDataSource.getById(id);\n"
            code += "    return model.toEntity();\n"
            code += "  }\n\n"
            
            code += "  @override\n"
            code += f"  Future<{self.entity_class}> create({self.entity_class} {self.feature_name}) async {{\n"
            code += f"    final model = {FileUtils.to_pascal_case(self.feature_name)}Model.fromEntity({self.feature_name});\n"
            code += "    final created = await _remoteDataSource.create(model);\n"
            code += "    return created.toEntity();\n"
            code += "  }\n\n"
            
            code += "  @override\n"
            code += f"  Future<{self.entity_class}> update(String id, {self.entity_class} {self.feature_name}) async {{\n"
            code += f"    final model = {FileUtils.to_pascal_case(self.feature_name)}Model.fromEntity({self.feature_name});\n"
            code += "    final updated = await _remoteDataSource.update(id, model);\n"
            code += "    return updated.toEntity();\n"
            code += "  }\n\n"
            
            code += "  @override\n"
            code += "  Future<void> delete(String id) async {\n"
            code += "    await _remoteDataSource.delete(id);\n"
            code += "  }\n"
        
        code += "}\n"
        
        return code
