"""
UseCase Generator
Generates use case classes
"""

from utils.file_utils import FileUtils


class UseCaseGenerator:
    """Generates use case code"""
    
    def __init__(self, feature_name: str, use_dartz: bool = True):
        self.feature_name = feature_name
        self.use_dartz = use_dartz
        self.class_name = "Get" + FileUtils.to_pascal_case(feature_name)
        self.entity_class = FileUtils.to_pascal_case(feature_name)
        self.repo_class = FileUtils.to_pascal_case(feature_name) + "Repository"
    
    def generate(self) -> str:
        """Generate use case code"""
        code = ""
        
        if self.use_dartz:
            code += "import 'package:dartz/dartz.dart';\n"
        
        code += f"import '../entities/{self.feature_name}.dart';\n"
        code += f"import '../repositories/{self.feature_name}_repository.dart';\n\n"
        
        code += f"/// Use case for getting {self.feature_name} data\n"
        code += f"///\n"
        code += f"/// Implements business logic for retrieving {self.feature_name}\n"
        code += f"class {self.class_name} {{\n"
        code += f"  {self.class_name}(this._repository);\n\n"
        code += f"  final I{self.repo_class} _repository;\n\n"
        
        if self.use_dartz:
            code += "  /// Execute the use case\n"
            code += f"  Future<Either<Exception, List<{self.entity_class}>>> call() async {{\n"
            code += "    return await _repository.getAll();\n"
            code += "  }\n\n"
            
            code += "  /// Get by ID\n"
            code += f"  Future<Either<Exception, {self.entity_class}>> getById(String id) async {{\n"
            code += "    return await _repository.getById(id);\n"
            code += "  }\n"
        else:
            code += "  Future<List<{self.entity_class}>> call() async {\n"
            code += "    return await _repository.getAll();\n"
            code += "  }\n\n"
            
            code += f"  Future<{self.entity_class}> getById(String id) async {{\n"
            code += "    return await _repository.getById(id);\n"
            code += "  }\n"
        
        code += "}\n"
        
        return code
