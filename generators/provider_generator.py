"""
Provider Generator
Generates Riverpod providers
"""

from utils.file_utils import FileUtils


class ProviderGenerator:
    """Generates provider code"""
    
    def __init__(
        self, 
        feature_name: str, 
        use_riverpod: bool = True,
        requires_auth: bool = True,
        existing_dio_provider: str = "",
        use_pagination: bool = False,
        pagination_type: str = "offset"  # offset, cursor, page
    ):
        self.feature_name = feature_name
        self.use_riverpod = use_riverpod
        self.requires_auth = requires_auth
        self.existing_dio_provider = existing_dio_provider
        self.use_pagination = use_pagination
        self.pagination_type = pagination_type
        self.entity_class = FileUtils.to_pascal_case(feature_name)
        # Convert feature_name to proper lowerCamelCase for provider names
        self.provider_prefix = FileUtils.to_lower_camel_case(feature_name)
        self.usecase_class = "Get" + self.entity_class
        self.repo_class = self.entity_class + "Repository"
        self.repo_impl_class = self.entity_class + "RepositoryImpl"
    
    def generate(self) -> str:
        """Generate provider code"""
        if not self.use_riverpod:
            return "// Riverpod not enabled\n"
        
        code = "import 'package:flutter_riverpod/flutter_riverpod.dart';\n"
        code += "import 'package:dio/dio.dart';\n"
        code += "import 'package:hive/hive.dart';\n\n"
        
        code += f"import '../domain/entities/{self.feature_name}.dart';\n"
        code += f"import '../domain/repositories/{self.feature_name}_repository.dart';\n"
        code += f"import '../domain/usecases/get_{self.feature_name}.dart';\n"
        code += f"import '../data/repositories/{self.feature_name}_repository_impl.dart';\n"
        code += f"import '../data/datasources/{self.feature_name}_remote_data_source.dart';\n"
        code += f"import '../data/datasources/{self.feature_name}_local_data_source.dart';\n"
        code += f"import '../data/models/{self.feature_name}_model.dart';\n"
        
        # Import pagination model if needed
        if self.use_pagination:
            code += "import '../../core/models/paginated_response.dart';\n"
        
        code += "\n"
        
        code += "// ============================================================================\n"
        code += "// DATA SOURCE PROVIDERS\n"
        code += "// ============================================================================\n\n"
        
        # Dio provider - check if using existing or create new
        dio_provider_name = self.existing_dio_provider if self.existing_dio_provider else "dioProvider"
        
        if not self.existing_dio_provider:
            if self.requires_auth:
                code += self._generate_authenticated_dio_provider()
            else:
                code += self._generate_unauthenticated_dio_provider()
        else:
            code += f"// Using existing Dio provider: {dio_provider_name}\n"
            code += f"// Make sure to import the file containing {dio_provider_name}\n\n"
        
        # Remote data source provider (using lowerCamelCase)
        code += f"/// {self.entity_class} remote data source provider\n"
        code += f"final {self.provider_prefix}RemoteDataSourceProvider = Provider<I{self.entity_class}RemoteDataSource>((ref) {{\n"
        code += f"  final dio = ref.watch({dio_provider_name});\n"
        code += f"  return {self.entity_class}RemoteDataSource(dio);\n"
        code += "});\n\n"
        
        # Hive box provider (using lowerCamelCase)
        code += f"/// {self.entity_class} Hive box provider\n"
        code += f"final {self.provider_prefix}BoxProvider = FutureProvider<Box<{self.entity_class}Model>>((ref) async {{\n"
        code += f"  await Hive.openBox<{self.entity_class}Model>('{self.feature_name}Box');\n"
        code += f"  return Hive.box<{self.entity_class}Model>('{self.feature_name}Box');\n"
        code += "});\n\n"
        
        # Local data source provider (using lowerCamelCase)
        code += f"/// {self.entity_class} local data source provider\n"
        code += f"final {self.provider_prefix}LocalDataSourceProvider = FutureProvider<I{self.entity_class}LocalDataSource>((ref) async {{\n"
        code += f"  final box = await ref.watch({self.provider_prefix}BoxProvider.future);\n"
        code += f"  return {self.entity_class}LocalDataSource(box);\n"
        code += "});\n\n"
        
        code += "// ============================================================================\n"
        code += "// REPOSITORY PROVIDER\n"
        code += "// ============================================================================\n\n"
        
        # Repository provider (using lowerCamelCase)
        code += f"/// {self.entity_class} repository provider\n"
        code += f"final {self.provider_prefix}RepositoryProvider = Provider<I{self.repo_class}>((ref) {{\n"
        code += f"  final remoteDataSource = ref.watch({self.provider_prefix}RemoteDataSourceProvider);\n"
        code += f"  final localDataSource = ref.watch({self.provider_prefix}LocalDataSourceProvider.future);\n\n"
        code += f"  return {self.repo_impl_class}(remoteDataSource, localDataSource as I{self.entity_class}LocalDataSource);\n"
        code += "});\n\n"
        
        code += "// ============================================================================\n"
        code += "// USE CASE PROVIDER\n"
        code += "// ============================================================================\n\n"
        
        # UseCase provider (using lowerCamelCase)
        code += f"/// {self.usecase_class} use case provider\n"
        code += f"final {self.provider_prefix}UseCaseProvider = Provider<{self.usecase_class}>((ref) {{\n"
        code += f"  final repository = ref.watch({self.provider_prefix}RepositoryProvider);\n"
        code += f"  return {self.usecase_class}(repository);\n"
        code += "});\n\n"
        
        code += "// ============================================================================\n"
        code += "// STATE PROVIDERS\n"
        code += "// ============================================================================\n\n"
        
        # State provider (using lowerCamelCase)
        code += f"/// {self.entity_class} list state provider\n"
        code += f"final {self.provider_prefix}ListProvider = FutureProvider<List<{self.entity_class}>>((ref) async {{\n"
        code += f"  final useCase = ref.watch({self.provider_prefix}UseCaseProvider);\n"
        code += "  final result = await useCase.call();\n"
        code += "  return result.fold(\n"
        code += "    (error) => throw error,\n"
        code += "    (data) => data,\n"
        code += "  );\n"
        code += "});\n\n"
        
        # Notifier provider (using lowerCamelCase)
        code += f"/// {self.entity_class} notifier provider\n"
        code += f"final {self.provider_prefix}NotifierProvider = StateNotifierProvider<{self.entity_class}Notifier, AsyncValue<List<{self.entity_class}>>>((ref) {{\n"
        code += f"  final useCase = ref.watch({self.provider_prefix}UseCaseProvider);\n"
        code += f"  return {self.entity_class}Notifier(useCase);\n"
        code += "});\n\n"
        
        # Add pagination providers if enabled
        if self.use_pagination:
            code += self._generate_pagination_providers()
        
        # Notifier class
        code += f"/// {self.entity_class} state notifier\n"
        code += f"class {self.entity_class}Notifier extends StateNotifier<AsyncValue<List<{self.entity_class}>>> {{\n"
        code += f"  {self.entity_class}Notifier(this._useCase) : super(const AsyncLoading()) {{\n"
        code += "    load();\n"
        code += "  }\n\n"
        code += f"  final {self.usecase_class} _useCase;\n\n"
        code += "  Future<void> load() async {\n"
        code += "    state = const AsyncLoading();\n"
        code += "    final result = await _useCase.call();\n"
        code += "    result.fold(\n"
        code += "      (error) => state = AsyncError(error, StackTrace.current),\n"
        code += "      (data) => state = AsyncData(data),\n"
        code += "    );\n"
        code += "  }\n\n"
        code += "  Future<void> refresh() => load();\n"
        code += "}\n"
        
        # Add pagination notifier if enabled
        if self.use_pagination:
            code += self._generate_pagination_notifier()
        
        return code
    
    def _generate_authenticated_dio_provider(self) -> str:
        """Generate authenticated Dio provider with token interceptor"""
        code = "/// Authenticated Dio instance provider with token interceptor\n"
        code += "final dioProvider = Provider<Dio>((ref) {\n"
        code += "  final dio = Dio(BaseOptions(\n"
        code += "    baseUrl: 'https://api.example.com', // TODO: Update with your API URL\n"
        code += "    connectTimeout: const Duration(seconds: 30),\n"
        code += "    receiveTimeout: const Duration(seconds: 30),\n"
        code += "    headers: {\n"
        code += "      'Content-Type': 'application/json',\n"
        code += "      'Accept': 'application/json',\n"
        code += "    },\n"
        code += "  ));\n\n"
        code += "  // Add auth interceptor\n"
        code += "  dio.interceptors.add(\n"
        code += "    InterceptorsWrapper(\n"
        code += "      onRequest: (options, handler) async {\n"
        code += "        // TODO: Get token from secure storage or auth provider\n"
        code += "        // final token = await ref.read(authTokenProvider.future);\n"
        code += "        // if (token != null) {\n"
        code += "        //   options.headers['Authorization'] = 'Bearer $token';\n"
        code += "        // }\n"
        code += "        return handler.next(options);\n"
        code += "      },\n"
        code += "      onError: (error, handler) async {\n"
        code += "        if (error.response?.statusCode == 401) {\n"
        code += "          // TODO: Handle token refresh or logout\n"
        code += "          // await ref.read(authNotifierProvider.notifier).refreshToken();\n"
        code += "        }\n"
        code += "        return handler.next(error);\n"
        code += "      },\n"
        code += "    ),\n"
        code += "  );\n\n"
        code += "  // Add logging interceptor (optional, for debugging)\n"
        code += "  dio.interceptors.add(LogInterceptor(\n"
        code += "    requestBody: true,\n"
        code += "    responseBody: true,\n"
        code += "  ));\n\n"
        code += "  return dio;\n"
        code += "});\n\n"
        return code
    
    def _generate_unauthenticated_dio_provider(self) -> str:
        """Generate simple Dio provider without authentication"""
        code = "/// Dio instance provider (no authentication required)\n"
        code += "final dioProvider = Provider<Dio>((ref) {\n"
        code += "  return Dio(BaseOptions(\n"
        code += "    baseUrl: 'https://api.example.com', // TODO: Update with your API URL\n"
        code += "    connectTimeout: const Duration(seconds: 30),\n"
        code += "    receiveTimeout: const Duration(seconds: 30),\n"
        code += "    headers: {\n"
        code += "      'Content-Type': 'application/json',\n"
        code += "      'Accept': 'application/json',\n"
        code += "    },\n"
        code += "  ));\n"
        code += "});\n\n"
        return code
    
    def _generate_pagination_providers(self) -> str:
        """Generate pagination-related providers"""
        code = f"/// {self.entity_class} paginated list provider\n"
        code += f"final {self.provider_prefix}PaginatedProvider = StateNotifierProvider<{self.entity_class}PaginationNotifier, PaginatedState<{self.entity_class}>>((ref) {{\n"
        code += f"  final useCase = ref.watch({self.provider_prefix}UseCaseProvider);\n"
        code += f"  return {self.entity_class}PaginationNotifier(useCase);\n"
        code += "});\n\n"
        return code
    
    def _generate_pagination_notifier(self) -> str:
        """Generate pagination notifier class"""
        code = "\n"
        code += f"/// {self.entity_class} pagination state notifier\n"
        code += f"class {self.entity_class}PaginationNotifier extends StateNotifier<PaginatedState<{self.entity_class}>> {{\n"
        code += f"  {self.entity_class}PaginationNotifier(this._useCase) : super(PaginatedState<{self.entity_class}>());\n\n"
        code += f"  final {self.usecase_class} _useCase;\n\n"
        
        if self.pagination_type == "offset":
            code += self._generate_offset_pagination_methods()
        elif self.pagination_type == "cursor":
            code += self._generate_cursor_pagination_methods()
        else:  # page-based
            code += self._generate_page_pagination_methods()
        
        code += "}\n"
        return code
    
    def _generate_offset_pagination_methods(self) -> str:
        """Generate offset-based pagination methods"""
        code = "  int _offset = 0;\n"
        code += "  static const int _limit = 20;\n\n"
        code += "  Future<void> loadInitial() async {\n"
        code += "    _offset = 0;\n"
        code += "    state = state.copyWith(isLoading: true, error: null);\n"
        code += "    \n"
        code += "    final result = await _useCase.callPaginated(offset: _offset, limit: _limit);\n"
        code += "    result.fold(\n"
        code += "      (error) => state = state.copyWith(isLoading: false, error: error),\n"
        code += "      (data) {\n"
        code += "        _offset += data.items.length;\n"
        code += "        state = state.copyWith(\n"
        code += "          isLoading: false,\n"
        code += "          items: data.items,\n"
        code += "          hasMore: data.hasMore,\n"
        code += "          total: data.total,\n"
        code += "        );\n"
        code += "      },\n"
        code += "    );\n"
        code += "  }\n\n"
        code += "  Future<void> loadMore() async {\n"
        code += "    if (state.isLoading || !state.hasMore) return;\n"
        code += "    \n"
        code += "    state = state.copyWith(isLoadingMore: true);\n"
        code += "    \n"
        code += "    final result = await _useCase.callPaginated(offset: _offset, limit: _limit);\n"
        code += "    result.fold(\n"
        code += "      (error) => state = state.copyWith(isLoadingMore: false, error: error),\n"
        code += "      (data) {\n"
        code += "        _offset += data.items.length;\n"
        code += "        state = state.copyWith(\n"
        code += "          isLoadingMore: false,\n"
        code += "          items: [...state.items, ...data.items],\n"
        code += "          hasMore: data.hasMore,\n"
        code += "        );\n"
        code += "      },\n"
        code += "    );\n"
        code += "  }\n\n"
        code += "  Future<void> refresh() async {\n"
        code += "    await loadInitial();\n"
        code += "  }\n"
        return code
    
    def _generate_cursor_pagination_methods(self) -> str:
        """Generate cursor-based pagination methods"""
        code = "  String? _cursor;\n"
        code += "  static const int _limit = 20;\n\n"
        code += "  Future<void> loadInitial() async {\n"
        code += "    _cursor = null;\n"
        code += "    state = state.copyWith(isLoading: true, error: null);\n"
        code += "    \n"
        code += "    final result = await _useCase.callPaginated(cursor: _cursor, limit: _limit);\n"
        code += "    result.fold(\n"
        code += "      (error) => state = state.copyWith(isLoading: false, error: error),\n"
        code += "      (data) {\n"
        code += "        _cursor = data.nextCursor;\n"
        code += "        state = state.copyWith(\n"
        code += "          isLoading: false,\n"
        code += "          items: data.items,\n"
        code += "          hasMore: data.nextCursor != null,\n"
        code += "        );\n"
        code += "      },\n"
        code += "    );\n"
        code += "  }\n\n"
        code += "  Future<void> loadMore() async {\n"
        code += "    if (state.isLoading || !state.hasMore) return;\n"
        code += "    \n"
        code += "    state = state.copyWith(isLoadingMore: true);\n"
        code += "    \n"
        code += "    final result = await _useCase.callPaginated(cursor: _cursor, limit: _limit);\n"
        code += "    result.fold(\n"
        code += "      (error) => state = state.copyWith(isLoadingMore: false, error: error),\n"
        code += "      (data) {\n"
        code += "        _cursor = data.nextCursor;\n"
        code += "        state = state.copyWith(\n"
        code += "          isLoadingMore: false,\n"
        code += "          items: [...state.items, ...data.items],\n"
        code += "          hasMore: data.nextCursor != null,\n"
        code += "        );\n"
        code += "      },\n"
        code += "    );\n"
        code += "  }\n\n"
        code += "  Future<void> refresh() async {\n"
        code += "    await loadInitial();\n"
        code += "  }\n"
        return code
    
    def _generate_page_pagination_methods(self) -> str:
        """Generate page-based pagination methods"""
        code = "  int _currentPage = 1;\n"
        code += "  static const int _pageSize = 20;\n\n"
        code += "  Future<void> loadInitial() async {\n"
        code += "    _currentPage = 1;\n"
        code += "    state = state.copyWith(isLoading: true, error: null);\n"
        code += "    \n"
        code += "    final result = await _useCase.callPaginated(page: _currentPage, pageSize: _pageSize);\n"
        code += "    result.fold(\n"
        code += "      (error) => state = state.copyWith(isLoading: false, error: error),\n"
        code += "      (data) {\n"
        code += "        state = state.copyWith(\n"
        code += "          isLoading: false,\n"
        code += "          items: data.items,\n"
        code += "          hasMore: _currentPage < data.totalPages,\n"
        code += "          total: data.total,\n"
        code += "          currentPage: _currentPage,\n"
        code += "          totalPages: data.totalPages,\n"
        code += "        );\n"
        code += "      },\n"
        code += "    );\n"
        code += "  }\n\n"
        code += "  Future<void> loadMore() async {\n"
        code += "    if (state.isLoading || !state.hasMore) return;\n"
        code += "    \n"
        code += "    _currentPage++;\n"
        code += "    state = state.copyWith(isLoadingMore: true);\n"
        code += "    \n"
        code += "    final result = await _useCase.callPaginated(page: _currentPage, pageSize: _pageSize);\n"
        code += "    result.fold(\n"
        code += "      (error) {\n"
        code += "        _currentPage--;\n"
        code += "        state = state.copyWith(isLoadingMore: false, error: error);\n"
        code += "      },\n"
        code += "      (data) {\n"
        code += "        state = state.copyWith(\n"
        code += "          isLoadingMore: false,\n"
        code += "          items: [...state.items, ...data.items],\n"
        code += "          hasMore: _currentPage < data.totalPages,\n"
        code += "          currentPage: _currentPage,\n"
        code += "        );\n"
        code += "      },\n"
        code += "    );\n"
        code += "  }\n\n"
        code += "  Future<void> goToPage(int page) async {\n"
        code += "    if (page < 1 || page > (state.totalPages ?? 1)) return;\n"
        code += "    _currentPage = page;\n"
        code += "    await loadInitial();\n"
        code += "  }\n\n"
        code += "  Future<void> refresh() async {\n"
        code += "    await loadInitial();\n"
        code += "  }\n"
        return code
