"""
DataSource Generator
Generates remote and local data source classes
"""

from utils.file_utils import FileUtils


class DataSourceGenerator:
    """Generates data source code"""
    
    def __init__(
        self, 
        feature_name: str, 
        use_retrofit: bool = False, 
        use_hive: bool = True,
        use_pagination: bool = False,
        pagination_type: str = "offset"  # offset, cursor, page
    ):
        self.feature_name = feature_name
        self.use_retrofit = use_retrofit
        self.use_hive = use_hive
        self.use_pagination = use_pagination
        self.pagination_type = pagination_type
        self.entity_class = FileUtils.to_pascal_case(feature_name)
        self.model_class = self.entity_class + "Model"
    
    def generate_remote(self) -> str:
        """Generate remote data source"""
        if self.use_retrofit:
            return self._generate_retrofit_remote()
        else:
            return self._generate_dio_remote()
    
    def generate_local(self) -> str:
        """Generate local data source"""
        if self.use_hive:
            return self._generate_hive_local()
        else:
            return self._generate_shared_prefs_local()
    
    def _generate_retrofit_remote(self) -> str:
        """Generate Retrofit remote data source"""
        code = "import 'package:dio/dio.dart';\n"
        code += "import 'package:retrofit/retrofit.dart';\n"
        code += f"import '../models/{self.feature_name}_model.dart';\n\n"
        code += f"part '{self.feature_name}_remote_data_source.g.dart';\n\n"
        
        code += f"/// Remote data source interface for {self.entity_class}\n"
        code += f"abstract class I{self.entity_class}RemoteDataSource {{\n"
        code += f"  Future<List<{self.model_class}>> getAll();\n"
        code += f"  Future<{self.model_class}> getById(String id);\n"
        code += f"  Future<{self.model_class}> create({self.model_class} model);\n"
        code += f"  Future<{self.model_class}> update(String id, {self.model_class} model);\n"
        code += "  Future<void> delete(String id);\n"
        code += "}\n\n"
        
        code += f"/// Retrofit implementation of remote data source\n"
        code += "@RestApi(baseUrl: 'https://api.example.com')\n"
        code += f"abstract class {self.entity_class}RemoteDataSource implements I{self.entity_class}RemoteDataSource {{\n"
        code += f"  factory {self.entity_class}RemoteDataSource(Dio dio, {{String? baseUrl}}) =\n"
        code += f"      _{self.entity_class}RemoteDataSource;\n\n"
        
        code += "  @override\n"
        code += f"  @GET('/{self.feature_name}s')\n"
        code += f"  Future<List<{self.model_class}>> getAll();\n\n"
        
        code += "  @override\n"
        code += f"  @GET('/{self.feature_name}s/{{id}}')\n"
        code += f"  Future<{self.model_class}> getById(@Path('id') String id);\n\n"
        
        code += "  @override\n"
        code += f"  @POST('/{self.feature_name}s')\n"
        code += f"  Future<{self.model_class}> create(@Body() {self.model_class} model);\n\n"
        
        code += "  @override\n"
        code += f"  @PUT('/{self.feature_name}s/{{id}}')\n"
        code += f"  Future<{self.model_class}> update(@Path('id') String id, @Body() {self.model_class} model);\n\n"
        
        code += "  @override\n"
        code += f"  @DELETE('/{self.feature_name}s/{{id}}')\n"
        code += "  Future<void> delete(@Path('id') String id);\n"
        
        code += "}\n"
        
        return code
    
    def _generate_dio_remote(self) -> str:
        """Generate Dio remote data source"""
        code = "import 'package:dio/dio.dart';\n"
        code += f"import '../models/{self.feature_name}_model.dart';\n"
        
        if self.use_pagination:
            code += "import '../../core/models/paginated_response.dart';\n"
        
        code += "\n"
        
        code += f"/// Remote data source interface for {self.entity_class}\n"
        code += f"abstract class I{self.entity_class}RemoteDataSource {{\n"
        code += f"  Future<List<{self.model_class}>> getAll();\n"
        code += f"  Future<{self.model_class}> getById(String id);\n"
        code += f"  Future<{self.model_class}> create({self.model_class} model);\n"
        code += f"  Future<{self.model_class}> update(String id, {self.model_class} model);\n"
        code += "  Future<void> delete(String id);\n"
        
        # Add pagination methods to interface
        if self.use_pagination:
            code += self._generate_pagination_interface_methods()
        
        code += "}\n\n"
        
        code += f"/// Dio implementation of remote data source\n"
        code += f"class {self.entity_class}RemoteDataSource implements I{self.entity_class}RemoteDataSource {{\n"
        code += f"  {self.entity_class}RemoteDataSource(this._dio);\n\n"
        code += "  final Dio _dio;\n"
        code += f"  static const String _baseEndpoint = '/{self.feature_name}s';\n\n"
        
        # Get all
        code += "  @override\n"
        code += f"  Future<List<{self.model_class}>> getAll() async {{\n"
        code += "    try {\n"
        code += "      final response = await _dio.get(_baseEndpoint);\n"
        code += "      final List<dynamic> data = response.data as List<dynamic>;\n"
        code += f"      return data.map((json) => {self.model_class}.fromJson(json as Map<String, dynamic>)).toList();\n"
        code += "    } catch (e) {\n"
        code += "      throw Exception('Failed to fetch data: $e');\n"
        code += "    }\n"
        code += "  }\n\n"
        
        # Get by ID
        code += "  @override\n"
        code += f"  Future<{self.model_class}> getById(String id) async {{\n"
        code += "    try {\n"
        code += "      final response = await _dio.get('$_baseEndpoint/$id');\n"
        code += f"      return {self.model_class}.fromJson(response.data as Map<String, dynamic>);\n"
        code += "    } catch (e) {\n"
        code += "      throw Exception('Failed to fetch data: $e');\n"
        code += "    }\n"
        code += "  }\n\n"
        
        # Create
        code += "  @override\n"
        code += f"  Future<{self.model_class}> create({self.model_class} model) async {{\n"
        code += "    try {\n"
        code += "      final response = await _dio.post(\n"
        code += "        _baseEndpoint,\n"
        code += "        data: model.toJson(),\n"
        code += "      );\n"
        code += f"      return {self.model_class}.fromJson(response.data as Map<String, dynamic>);\n"
        code += "    } catch (e) {\n"
        code += "      throw Exception('Failed to create data: $e');\n"
        code += "    }\n"
        code += "  }\n\n"
        
        # Update
        code += "  @override\n"
        code += f"  Future<{self.model_class}> update(String id, {self.model_class} model) async {{\n"
        code += "    try {\n"
        code += "      final response = await _dio.put(\n"
        code += "        '$_baseEndpoint/$id',\n"
        code += "        data: model.toJson(),\n"
        code += "      );\n"
        code += f"      return {self.model_class}.fromJson(response.data as Map<String, dynamic>);\n"
        code += "    } catch (e) {\n"
        code += "      throw Exception('Failed to update data: $e');\n"
        code += "    }\n"
        code += "  }\n\n"
        
        # Delete
        code += "  @override\n"
        code += "  Future<void> delete(String id) async {\n"
        code += "    try {\n"
        code += "      await _dio.delete('$_baseEndpoint/$id');\n"
        code += "    } catch (e) {\n"
        code += "      throw Exception('Failed to delete data: $e');\n"
        code += "    }\n"
        code += "  }\n"
        
        # Add pagination implementation methods
        if self.use_pagination:
            code += self._generate_pagination_implementation_methods()
        
        code += "}\n"
        
        return code
    
    def _generate_pagination_interface_methods(self) -> str:
        """Generate pagination method signatures for interface"""
        code = "\n  // Pagination methods\n"
        
        if self.pagination_type == "offset":
            code += f"  Future<PaginatedResponse<{self.model_class}>> getAllPaginated({{\n"
            code += "    int offset = 0,\n"
            code += "    int limit = 20,\n"
            code += "    String? searchQuery,\n"
            code += "    Map<String, dynamic>? filters,\n"
            code += "  });\n"
        elif self.pagination_type == "cursor":
            code += f"  Future<PaginatedResponse<{self.model_class}>> getAllPaginated({{\n"
            code += "    String? cursor,\n"
            code += "    int limit = 20,\n"
            code += "    String? searchQuery,\n"
            code += "    Map<String, dynamic>? filters,\n"
            code += "  });\n"
        else:  # page-based
            code += f"  Future<PaginatedResponse<{self.model_class}>> getAllPaginated({{\n"
            code += "    int page = 1,\n"
            code += "    int pageSize = 20,\n"
            code += "    String? searchQuery,\n"
            code += "    Map<String, dynamic>? filters,\n"
            code += "  });\n"
        
        return code
    
    def _generate_pagination_implementation_methods(self) -> str:
        """Generate pagination method implementations"""
        code = "\n"
        
        if self.pagination_type == "offset":
            code += self._generate_offset_pagination_method()
        elif self.pagination_type == "cursor":
            code += self._generate_cursor_pagination_method()
        else:  # page-based
            code += self._generate_page_pagination_method()
        
        return code
    
    def _generate_offset_pagination_method(self) -> str:
        """Generate offset-based pagination method"""
        code = "  @override\n"
        code += f"  Future<PaginatedResponse<{self.model_class}>> getAllPaginated({{\n"
        code += "    int offset = 0,\n"
        code += "    int limit = 20,\n"
        code += "    String? searchQuery,\n"
        code += "    Map<String, dynamic>? filters,\n"
        code += "  }) async {\n"
        code += "    try {\n"
        code += "      final queryParams = <String, dynamic>{\n"
        code += "        'offset': offset,\n"
        code += "        'limit': limit,\n"
        code += "        if (searchQuery != null && searchQuery.isNotEmpty) 'q': searchQuery,\n"
        code += "        ...?filters,\n"
        code += "      };\n\n"
        code += "      final response = await _dio.get(\n"
        code += "        _baseEndpoint,\n"
        code += "        queryParameters: queryParams,\n"
        code += "      );\n\n"
        code += "      final Map<String, dynamic> data = response.data as Map<String, dynamic>;\n"
        code += "      \n"
        code += "      // Adjust these keys based on your API response format\n"
        code += "      final List<dynamic> items = data['items'] ?? data['data'] ?? [];\n"
        code += "      final int total = data['total'] ?? data['count'] ?? items.length;\n"
        code += "      final bool hasMore = (offset + items.length) < total;\n\n"
        code += f"      return PaginatedResponse<{self.model_class}>(\n"
        code += f"        items: items.map((json) => {self.model_class}.fromJson(json as Map<String, dynamic>)).toList(),\n"
        code += "        total: total,\n"
        code += "        hasMore: hasMore,\n"
        code += "        offset: offset,\n"
        code += "        limit: limit,\n"
        code += "      );\n"
        code += "    } catch (e) {\n"
        code += "      throw Exception('Failed to fetch paginated data: $e');\n"
        code += "    }\n"
        code += "  }\n"
        return code
    
    def _generate_cursor_pagination_method(self) -> str:
        """Generate cursor-based pagination method"""
        code = "  @override\n"
        code += f"  Future<PaginatedResponse<{self.model_class}>> getAllPaginated({{\n"
        code += "    String? cursor,\n"
        code += "    int limit = 20,\n"
        code += "    String? searchQuery,\n"
        code += "    Map<String, dynamic>? filters,\n"
        code += "  }) async {\n"
        code += "    try {\n"
        code += "      final queryParams = <String, dynamic>{\n"
        code += "        'limit': limit,\n"
        code += "        if (cursor != null) 'cursor': cursor,\n"
        code += "        if (searchQuery != null && searchQuery.isNotEmpty) 'q': searchQuery,\n"
        code += "        ...?filters,\n"
        code += "      };\n\n"
        code += "      final response = await _dio.get(\n"
        code += "        _baseEndpoint,\n"
        code += "        queryParameters: queryParams,\n"
        code += "      );\n\n"
        code += "      final Map<String, dynamic> data = response.data as Map<String, dynamic>;\n"
        code += "      \n"
        code += "      // Adjust these keys based on your API response format\n"
        code += "      final List<dynamic> items = data['items'] ?? data['data'] ?? [];\n"
        code += "      final String? nextCursor = data['next_cursor'] ?? data['nextCursor'];\n"
        code += "      final String? prevCursor = data['prev_cursor'] ?? data['previousCursor'];\n\n"
        code += f"      return PaginatedResponse<{self.model_class}>(\n"
        code += f"        items: items.map((json) => {self.model_class}.fromJson(json as Map<String, dynamic>)).toList(),\n"
        code += "        hasMore: nextCursor != null,\n"
        code += "        nextCursor: nextCursor,\n"
        code += "        previousCursor: prevCursor,\n"
        code += "        limit: limit,\n"
        code += "      );\n"
        code += "    } catch (e) {\n"
        code += "      throw Exception('Failed to fetch paginated data: $e');\n"
        code += "    }\n"
        code += "  }\n"
        return code
    
    def _generate_page_pagination_method(self) -> str:
        """Generate page-based pagination method"""
        code = "  @override\n"
        code += f"  Future<PaginatedResponse<{self.model_class}>> getAllPaginated({{\n"
        code += "    int page = 1,\n"
        code += "    int pageSize = 20,\n"
        code += "    String? searchQuery,\n"
        code += "    Map<String, dynamic>? filters,\n"
        code += "  }) async {\n"
        code += "    try {\n"
        code += "      final queryParams = <String, dynamic>{\n"
        code += "        'page': page,\n"
        code += "        'page_size': pageSize,  // or 'per_page', 'limit' depending on your API\n"
        code += "        if (searchQuery != null && searchQuery.isNotEmpty) 'q': searchQuery,\n"
        code += "        ...?filters,\n"
        code += "      };\n\n"
        code += "      final response = await _dio.get(\n"
        code += "        _baseEndpoint,\n"
        code += "        queryParameters: queryParams,\n"
        code += "      );\n\n"
        code += "      final Map<String, dynamic> data = response.data as Map<String, dynamic>;\n"
        code += "      \n"
        code += "      // Adjust these keys based on your API response format\n"
        code += "      final List<dynamic> items = data['items'] ?? data['data'] ?? [];\n"
        code += "      final int total = data['total'] ?? data['count'] ?? 0;\n"
        code += "      final int totalPages = data['total_pages'] ?? data['totalPages'] ?? \n"
        code += "          (total / pageSize).ceil();\n\n"
        code += f"      return PaginatedResponse<{self.model_class}>(\n"
        code += f"        items: items.map((json) => {self.model_class}.fromJson(json as Map<String, dynamic>)).toList(),\n"
        code += "        total: total,\n"
        code += "        hasMore: page < totalPages,\n"
        code += "        currentPage: page,\n"
        code += "        totalPages: totalPages,\n"
        code += "        pageSize: pageSize,\n"
        code += "      );\n"
        code += "    } catch (e) {\n"
        code += "      throw Exception('Failed to fetch paginated data: $e');\n"
        code += "    }\n"
        code += "  }\n"
        return code
    
    def _generate_hive_local(self) -> str:
        """Generate Hive local data source"""
        code = "import 'package:hive/hive.dart';\n"
        code += f"import '../models/{self.feature_name}_model.dart';\n\n"
        
        code += f"/// Local data source interface for {self.entity_class}\n"
        code += f"abstract class I{self.entity_class}LocalDataSource {{\n"
        code += f"  Future<List<{self.model_class}>> getAll();\n"
        code += f"  Future<{self.model_class}?> getById(String id);\n"
        code += f"  Future<void> cache({self.model_class} model);\n"
        code += f"  Future<void> cacheAll(List<{self.model_class}> models);\n"
        code += "  Future<void> delete(String id);\n"
        code += "  Future<void> clearCache();\n"
        code += "}\n\n"
        
        code += f"/// Hive implementation of local data source\n"
        code += f"class {self.entity_class}LocalDataSource implements I{self.entity_class}LocalDataSource {{\n"
        code += f"  {self.entity_class}LocalDataSource(this._box);\n\n"
        code += f"  final Box<{self.model_class}> _box;\n\n"
        
        # Get all
        code += "  @override\n"
        code += f"  Future<List<{self.model_class}>> getAll() async {{\n"
        code += "    return _box.values.toList();\n"
        code += "  }\n\n"
        
        # Get by ID
        code += "  @override\n"
        code += f"  Future<{self.model_class}?> getById(String id) async {{\n"
        code += "    return _box.get(id);\n"
        code += "  }\n\n"
        
        # Cache
        code += "  @override\n"
        code += f"  Future<void> cache({self.model_class} model) async {{\n"
        code += "    await _box.put(model.id, model);\n"
        code += "  }\n\n"
        
        # Cache all
        code += "  @override\n"
        code += f"  Future<void> cacheAll(List<{self.model_class}> models) async {{\n"
        code += "    final map = {for (var model in models) model.id: model};\n"
        code += "    await _box.putAll(map);\n"
        code += "  }\n\n"
        
        # Delete
        code += "  @override\n"
        code += "  Future<void> delete(String id) async {\n"
        code += "    await _box.delete(id);\n"
        code += "  }\n\n"
        
        # Clear cache
        code += "  @override\n"
        code += "  Future<void> clearCache() async {\n"
        code += "    await _box.clear();\n"
        code += "  }\n"
        
        code += "}\n"
        
        return code
    
    def _generate_shared_prefs_local(self) -> str:
        """Generate SharedPreferences local data source"""
        code = "import 'dart:convert';\n"
        code += "import 'package:shared_preferences/shared_preferences.dart';\n"
        code += f"import '../models/{self.feature_name}_model.dart';\n\n"
        
        code += f"/// Local data source interface for {self.entity_class}\n"
        code += f"abstract class I{self.entity_class}LocalDataSource {{\n"
        code += f"  Future<List<{self.model_class}>> getAll();\n"
        code += f"  Future<void> cacheAll(List<{self.model_class}> models);\n"
        code += "  Future<void> clearCache();\n"
        code += "}\n\n"
        
        code += f"/// SharedPreferences implementation of local data source\n"
        code += f"class {self.entity_class}LocalDataSource implements I{self.entity_class}LocalDataSource {{\n"
        code += f"  {self.entity_class}LocalDataSource(this._prefs);\n\n"
        code += "  final SharedPreferences _prefs;\n"
        code += f"  static const String _cacheKey = '{self.feature_name}_cache';\n\n"
        
        code += "  @override\n"
        code += f"  Future<List<{self.model_class}>> getAll() async {{\n"
        code += "    final jsonString = _prefs.getString(_cacheKey);\n"
        code += "    if (jsonString == null) return [];\n"
        code += "    final List<dynamic> jsonList = json.decode(jsonString) as List<dynamic>;\n"
        code += f"    return jsonList.map((json) => {self.model_class}.fromJson(json as Map<String, dynamic>)).toList();\n"
        code += "  }\n\n"
        
        code += "  @override\n"
        code += f"  Future<void> cacheAll(List<{self.model_class}> models) async {{\n"
        code += "    final jsonList = models.map((model) => model.toJson()).toList();\n"
        code += "    await _prefs.setString(_cacheKey, json.encode(jsonList));\n"
        code += "  }\n\n"
        
        code += "  @override\n"
        code += "  Future<void> clearCache() async {\n"
        code += "    await _prefs.remove(_cacheKey);\n"
        code += "  }\n"
        
        code += "}\n"
        
        return code
