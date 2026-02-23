"""
Common Models Generator
Generates common/shared models used across features
"""

from utils.file_utils import FileUtils


class CommonModelsGenerator:
    """Generates common model templates"""
    
    def __init__(self, use_freezed: bool = True):
        self.use_freezed = use_freezed
    
    def generate_api_response_model(self) -> str:
        """Generate generic API response wrapper model"""
        if self.use_freezed:
            return self._generate_freezed_api_response()
        return self._generate_plain_api_response()
    
    def _generate_freezed_api_response(self) -> str:
        code = "import 'package:freezed_annotation/freezed_annotation.dart';\n\n"
        code += "part 'api_response.freezed.dart';\n"
        code += "part 'api_response.g.dart';\n\n"
        
        code += "/// Generic API response wrapper\n"
        code += "/// Wraps API responses with status, message, and data\n"
        code += "@Freezed(genericArgumentFactories: true)\n"
        code += "class ApiResponse<T> with _$ApiResponse<T> {\n"
        code += "  const factory ApiResponse({\n"
        code += "    required bool success,\n"
        code += "    String? message,\n"
        code += "    T? data,\n"
        code += "    @Default({}) Map<String, dynamic> meta,\n"
        code += "    List<ApiError>? errors,\n"
        code += "  }) = _ApiResponse<T>;\n\n"
        code += "  factory ApiResponse.fromJson(\n"
        code += "    Map<String, dynamic> json,\n"
        code += "    T Function(Object? json) fromJsonT,\n"
        code += "  ) => _$ApiResponseFromJson(json, fromJsonT);\n"
        code += "}\n\n"
        
        code += "/// API error model\n"
        code += "@freezed\n"
        code += "class ApiError with _$ApiError {\n"
        code += "  const factory ApiError({\n"
        code += "    required String code,\n"
        code += "    required String message,\n"
        code += "    String? field,\n"
        code += "  }) = _ApiError;\n\n"
        code += "  factory ApiError.fromJson(Map<String, dynamic> json) =>\n"
        code += "      _$ApiErrorFromJson(json);\n"
        code += "}\n"
        
        return code
    
    def _generate_plain_api_response(self) -> str:
        code = "/// Generic API response wrapper\n"
        code += "class ApiResponse<T> {\n"
        code += "  ApiResponse({\n"
        code += "    required this.success,\n"
        code += "    this.message,\n"
        code += "    this.data,\n"
        code += "    this.meta = const {},\n"
        code += "    this.errors,\n"
        code += "  });\n\n"
        
        code += "  final bool success;\n"
        code += "  final String? message;\n"
        code += "  final T? data;\n"
        code += "  final Map<String, dynamic> meta;\n"
        code += "  final List<ApiError>? errors;\n\n"
        
        code += "  factory ApiResponse.fromJson(\n"
        code += "    Map<String, dynamic> json,\n"
        code += "    T Function(Object? json) fromJsonT,\n"
        code += "  ) {\n"
        code += "    return ApiResponse(\n"
        code += "      success: json['success'] as bool,\n"
        code += "      message: json['message'] as String?,\n"
        code += "      data: json['data'] != null ? fromJsonT(json['data']) : null,\n"
        code += "      meta: json['meta'] as Map<String, dynamic>? ?? {},\n"
        code += "      errors: (json['errors'] as List<dynamic>?)\n"
        code += "          ?.map((e) => ApiError.fromJson(e as Map<String, dynamic>))\n"
        code += "          .toList(),\n"
        code += "    );\n"
        code += "  }\n"
        code += "}\n\n"
        
        code += "/// API error model\n"
        code += "class ApiError {\n"
        code += "  ApiError({\n"
        code += "    required this.code,\n"
        code += "    required this.message,\n"
        code += "    this.field,\n"
        code += "  });\n\n"
        
        code += "  final String code;\n"
        code += "  final String message;\n"
        code += "  final String? field;\n\n"
        
        code += "  factory ApiError.fromJson(Map<String, dynamic> json) {\n"
        code += "    return ApiError(\n"
        code += "      code: json['code'] as String,\n"
        code += "      message: json['message'] as String,\n"
        code += "      field: json['field'] as String?,\n"
        code += "    );\n"
        code += "  }\n"
        code += "}\n"
        
        return code
    
    def generate_result_model(self) -> str:
        """Generate Either-like Result model for error handling"""
        code = "/// A Result type that represents either success or failure\n"
        code += "/// Similar to Either from dartz but simpler\n"
        code += "sealed class Result<T> {\n"
        code += "  const Result();\n\n"
        
        code += "  /// Creates a success result\n"
        code += "  factory Result.success(T data) = Success<T>;\n\n"
        code += "  /// Creates a failure result\n"
        code += "  factory Result.failure(Failure failure) = Fail<T>;\n\n"
        
        code += "  /// Returns true if this is a success\n"
        code += "  bool get isSuccess => this is Success<T>;\n\n"
        
        code += "  /// Returns true if this is a failure\n"
        code += "  bool get isFailure => this is Fail<T>;\n\n"
        
        code += "  /// Folds the result into a single value\n"
        code += "  R fold<R>(R Function(Failure failure) onFailure, R Function(T data) onSuccess) {\n"
        code += "    return switch (this) {\n"
        code += "      Success<T>(:final data) => onSuccess(data),\n"
        code += "      Fail<T>(:final failure) => onFailure(failure),\n"
        code += "    };\n"
        code += "  }\n\n"
        
        code += "  /// Maps the success value\n"
        code += "  Result<R> map<R>(R Function(T data) transform) {\n"
        code += "    return switch (this) {\n"
        code += "      Success<T>(:final data) => Result.success(transform(data)),\n"
        code += "      Fail<T>(:final failure) => Result.failure(failure),\n"
        code += "    };\n"
        code += "  }\n\n"
        
        code += "  /// Returns the success value or null\n"
        code += "  T? getOrNull() {\n"
        code += "    return switch (this) {\n"
        code += "      Success<T>(:final data) => data,\n"
        code += "      Fail<T>() => null,\n"
        code += "    };\n"
        code += "  }\n\n"
        
        code += "  /// Returns the success value or a default\n"
        code += "  T getOrElse(T defaultValue) {\n"
        code += "    return switch (this) {\n"
        code += "      Success<T>(:final data) => data,\n"
        code += "      Fail<T>() => defaultValue,\n"
        code += "    };\n"
        code += "  }\n"
        code += "}\n\n"
        
        code += "/// Success result\n"
        code += "final class Success<T> extends Result<T> {\n"
        code += "  const Success(this.data);\n"
        code += "  final T data;\n"
        code += "}\n\n"
        
        code += "/// Failure result\n"
        code += "final class Fail<T> extends Result<T> {\n"
        code += "  const Fail(this.failure);\n"
        code += "  final Failure failure;\n"
        code += "}\n\n"
        
        code += "/// Base failure class\n"
        code += "abstract class Failure {\n"
        code += "  const Failure([this.message]);\n"
        code += "  final String? message;\n\n"
        
        code += "  @override\n"
        code += "  String toString() => message ?? runtimeType.toString();\n"
        code += "}\n\n"
        
        code += "/// Server failure\n"
        code += "class ServerFailure extends Failure {\n"
        code += "  const ServerFailure([super.message]);\n"
        code += "}\n\n"
        
        code += "/// Cache failure\n"
        code += "class CacheFailure extends Failure {\n"
        code += "  const CacheFailure([super.message]);\n"
        code += "}\n\n"
        
        code += "/// Network failure\n"
        code += "class NetworkFailure extends Failure {\n"
        code += "  const NetworkFailure([super.message = 'No internet connection']);\n"
        code += "}\n\n"
        
        code += "/// Validation failure\n"
        code += "class ValidationFailure extends Failure {\n"
        code += "  const ValidationFailure(this.errors, [super.message]);\n"
        code += "  final Map<String, List<String>> errors;\n"
        code += "}\n\n"
        
        code += "/// Unauthorized failure\n"
        code += "class UnauthorizedFailure extends Failure {\n"
        code += "  const UnauthorizedFailure([super.message = 'Unauthorized']);\n"
        code += "}\n"
        
        return code
    
    def generate_loading_state_model(self) -> str:
        """Generate loading state model for UI state management"""
        code = "/// Represents different loading states for UI\n"
        code += "sealed class LoadingState<T> {\n"
        code += "  const LoadingState();\n\n"
        
        code += "  /// Initial state before any action\n"
        code += "  factory LoadingState.initial() = Initial<T>;\n\n"
        
        code += "  /// Loading state\n"
        code += "  factory LoadingState.loading() = Loading<T>;\n\n"
        
        code += "  /// Success state with data\n"
        code += "  factory LoadingState.success(T data) = Loaded<T>;\n\n"
        
        code += "  /// Error state with message\n"
        code += "  factory LoadingState.error(String message) = Error<T>;\n\n"
        
        code += "  /// Check states\n"
        code += "  bool get isInitial => this is Initial<T>;\n"
        code += "  bool get isLoading => this is Loading<T>;\n"
        code += "  bool get isSuccess => this is Loaded<T>;\n"
        code += "  bool get isError => this is Error<T>;\n\n"
        
        code += "  /// Get data if success\n"
        code += "  T? get data => switch (this) {\n"
        code += "    Loaded<T>(:final data) => data,\n"
        code += "    _ => null,\n"
        code += "  };\n\n"
        
        code += "  /// Get error message if error\n"
        code += "  String? get errorMessage => switch (this) {\n"
        code += "    Error<T>(:final message) => message,\n"
        code += "    _ => null,\n"
        code += "  };\n\n"
        
        code += "  /// Pattern match on state\n"
        code += "  R when<R>({\n"
        code += "    required R Function() initial,\n"
        code += "    required R Function() loading,\n"
        code += "    required R Function(T data) success,\n"
        code += "    required R Function(String message) error,\n"
        code += "  }) {\n"
        code += "    return switch (this) {\n"
        code += "      Initial<T>() => initial(),\n"
        code += "      Loading<T>() => loading(),\n"
        code += "      Loaded<T>(:final data) => success(data),\n"
        code += "      Error<T>(:final message) => error(message),\n"
        code += "    };\n"
        code += "  }\n\n"
        
        code += "  /// Pattern match with optional handlers\n"
        code += "  R maybeWhen<R>({\n"
        code += "    R Function()? initial,\n"
        code += "    R Function()? loading,\n"
        code += "    R Function(T data)? success,\n"
        code += "    R Function(String message)? error,\n"
        code += "    required R Function() orElse,\n"
        code += "  }) {\n"
        code += "    return switch (this) {\n"
        code += "      Initial<T>() => initial?.call() ?? orElse(),\n"
        code += "      Loading<T>() => loading?.call() ?? orElse(),\n"
        code += "      Loaded<T>(:final data) => success?.call(data) ?? orElse(),\n"
        code += "      Error<T>(:final message) => error?.call(message) ?? orElse(),\n"
        code += "    };\n"
        code += "  }\n"
        code += "}\n\n"
        
        code += "final class Initial<T> extends LoadingState<T> {\n"
        code += "  const Initial();\n"
        code += "}\n\n"
        
        code += "final class Loading<T> extends LoadingState<T> {\n"
        code += "  const Loading();\n"
        code += "}\n\n"
        
        code += "final class Loaded<T> extends LoadingState<T> {\n"
        code += "  const Loaded(this.data);\n"
        code += "  final T data;\n"
        code += "}\n\n"
        
        code += "final class Error<T> extends LoadingState<T> {\n"
        code += "  const Error(this.message);\n"
        code += "  final String message;\n"
        code += "}\n"
        
        return code
    
    def generate_form_state_model(self) -> str:
        """Generate form state model for form handling"""
        code = "import 'package:flutter/foundation.dart';\n\n"
        
        code += "/// Form submission state\n"
        code += "enum FormStatus {\n"
        code += "  initial,\n"
        code += "  loading,\n"
        code += "  success,\n"
        code += "  failure,\n"
        code += "}\n\n"
        
        code += "/// Generic form state for form management\n"
        code += "@immutable\n"
        code += "class FormState<T> {\n"
        code += "  const FormState({\n"
        code += "    this.status = FormStatus.initial,\n"
        code += "    this.data,\n"
        code += "    this.errorMessage,\n"
        code += "    this.fieldErrors = const {},\n"
        code += "    this.isValid = false,\n"
        code += "  });\n\n"
        
        code += "  final FormStatus status;\n"
        code += "  final T? data;\n"
        code += "  final String? errorMessage;\n"
        code += "  final Map<String, String> fieldErrors;\n"
        code += "  final bool isValid;\n\n"
        
        code += "  bool get isLoading => status == FormStatus.loading;\n"
        code += "  bool get isSuccess => status == FormStatus.success;\n"
        code += "  bool get isFailure => status == FormStatus.failure;\n"
        code += "  bool get hasFieldErrors => fieldErrors.isNotEmpty;\n\n"
        
        code += "  /// Get error for a specific field\n"
        code += "  String? getFieldError(String field) => fieldErrors[field];\n\n"
        
        code += "  /// Check if a field has an error\n"
        code += "  bool hasFieldError(String field) => fieldErrors.containsKey(field);\n\n"
        
        code += "  FormState<T> copyWith({\n"
        code += "    FormStatus? status,\n"
        code += "    T? data,\n"
        code += "    String? errorMessage,\n"
        code += "    Map<String, String>? fieldErrors,\n"
        code += "    bool? isValid,\n"
        code += "  }) {\n"
        code += "    return FormState<T>(\n"
        code += "      status: status ?? this.status,\n"
        code += "      data: data ?? this.data,\n"
        code += "      errorMessage: errorMessage,\n"
        code += "      fieldErrors: fieldErrors ?? this.fieldErrors,\n"
        code += "      isValid: isValid ?? this.isValid,\n"
        code += "    );\n"
        code += "  }\n\n"
        
        code += "  /// Factory methods\n"
        code += "  factory FormState.initial() => const FormState();\n\n"
        
        code += "  factory FormState.loading() => const FormState(\n"
        code += "    status: FormStatus.loading,\n"
        code += "  );\n\n"
        
        code += "  factory FormState.success(T data) => FormState(\n"
        code += "    status: FormStatus.success,\n"
        code += "    data: data,\n"
        code += "  );\n\n"
        
        code += "  factory FormState.failure(String message, {Map<String, String>? fieldErrors}) =>\n"
        code += "      FormState(\n"
        code += "        status: FormStatus.failure,\n"
        code += "        errorMessage: message,\n"
        code += "        fieldErrors: fieldErrors ?? {},\n"
        code += "      );\n"
        code += "}\n"
        
        return code
    
    def generate_date_range_model(self) -> str:
        """Generate date range model"""
        if self.use_freezed:
            code = "import 'package:freezed_annotation/freezed_annotation.dart';\n\n"
            code += "part 'date_range.freezed.dart';\n"
            code += "part 'date_range.g.dart';\n\n"
            
            code += "/// Date range model for date filtering\n"
            code += "@freezed\n"
            code += "class DateRangeModel with _$DateRangeModel {\n"
            code += "  const DateRangeModel._();\n\n"
            code += "  const factory DateRangeModel({\n"
            code += "    required DateTime startDate,\n"
            code += "    required DateTime endDate,\n"
            code += "  }) = _DateRangeModel;\n\n"
            
            code += "  factory DateRangeModel.fromJson(Map<String, dynamic> json) =>\n"
            code += "      _$DateRangeModelFromJson(json);\n\n"
            
            code += "  /// Check if a date is within the range\n"
            code += "  bool contains(DateTime date) {\n"
            code += "    return date.isAfter(startDate.subtract(const Duration(days: 1))) &&\n"
            code += "        date.isBefore(endDate.add(const Duration(days: 1)));\n"
            code += "  }\n\n"
            
            code += "  /// Get the duration of the range\n"
            code += "  Duration get duration => endDate.difference(startDate);\n\n"
            
            code += "  /// Get the number of days in the range\n"
            code += "  int get days => duration.inDays + 1;\n\n"
            
            code += "  /// Predefined ranges\n"
            code += "  static DateRangeModel today() {\n"
            code += "    final now = DateTime.now();\n"
            code += "    final start = DateTime(now.year, now.month, now.day);\n"
            code += "    return DateRangeModel(startDate: start, endDate: start);\n"
            code += "  }\n\n"
            
            code += "  static DateRangeModel thisWeek() {\n"
            code += "    final now = DateTime.now();\n"
            code += "    final start = now.subtract(Duration(days: now.weekday - 1));\n"
            code += "    final end = start.add(const Duration(days: 6));\n"
            code += "    return DateRangeModel(\n"
            code += "      startDate: DateTime(start.year, start.month, start.day),\n"
            code += "      endDate: DateTime(end.year, end.month, end.day),\n"
            code += "    );\n"
            code += "  }\n\n"
            
            code += "  static DateRangeModel thisMonth() {\n"
            code += "    final now = DateTime.now();\n"
            code += "    final start = DateTime(now.year, now.month, 1);\n"
            code += "    final end = DateTime(now.year, now.month + 1, 0);\n"
            code += "    return DateRangeModel(startDate: start, endDate: end);\n"
            code += "  }\n\n"
            
            code += "  static DateRangeModel lastNDays(int days) {\n"
            code += "    final now = DateTime.now();\n"
            code += "    final end = DateTime(now.year, now.month, now.day);\n"
            code += "    final start = end.subtract(Duration(days: days - 1));\n"
            code += "    return DateRangeModel(startDate: start, endDate: end);\n"
            code += "  }\n"
            code += "}\n"
        else:
            code = "/// Date range model for date filtering\n"
            code += "class DateRangeModel {\n"
            code += "  const DateRangeModel({\n"
            code += "    required this.startDate,\n"
            code += "    required this.endDate,\n"
            code += "  });\n\n"
            
            code += "  final DateTime startDate;\n"
            code += "  final DateTime endDate;\n\n"
            
            code += "  bool contains(DateTime date) {\n"
            code += "    return date.isAfter(startDate.subtract(const Duration(days: 1))) &&\n"
            code += "        date.isBefore(endDate.add(const Duration(days: 1)));\n"
            code += "  }\n\n"
            
            code += "  Duration get duration => endDate.difference(startDate);\n"
            code += "  int get days => duration.inDays + 1;\n"
            code += "}\n"
        
        return code
    
    def generate_filter_model(self) -> str:
        """Generate generic filter model for list filtering"""
        code = "/// Generic filter model for list filtering\n"
        code += "class FilterModel {\n"
        code += "  const FilterModel({\n"
        code += "    this.searchQuery,\n"
        code += "    this.sortBy,\n"
        code += "    this.sortOrder = SortOrder.ascending,\n"
        code += "    this.filters = const {},\n"
        code += "    this.dateRange,\n"
        code += "  });\n\n"
        
        code += "  final String? searchQuery;\n"
        code += "  final String? sortBy;\n"
        code += "  final SortOrder sortOrder;\n"
        code += "  final Map<String, dynamic> filters;\n"
        code += "  final DateRangeModel? dateRange;\n\n"
        
        code += "  bool get hasFilters =>\n"
        code += "      searchQuery != null ||\n"
        code += "      sortBy != null ||\n"
        code += "      filters.isNotEmpty ||\n"
        code += "      dateRange != null;\n\n"
        
        code += "  FilterModel copyWith({\n"
        code += "    String? searchQuery,\n"
        code += "    String? sortBy,\n"
        code += "    SortOrder? sortOrder,\n"
        code += "    Map<String, dynamic>? filters,\n"
        code += "    DateRangeModel? dateRange,\n"
        code += "  }) {\n"
        code += "    return FilterModel(\n"
        code += "      searchQuery: searchQuery ?? this.searchQuery,\n"
        code += "      sortBy: sortBy ?? this.sortBy,\n"
        code += "      sortOrder: sortOrder ?? this.sortOrder,\n"
        code += "      filters: filters ?? this.filters,\n"
        code += "      dateRange: dateRange ?? this.dateRange,\n"
        code += "    );\n"
        code += "  }\n\n"
        
        code += "  Map<String, dynamic> toQueryParams() {\n"
        code += "    return {\n"
        code += "      if (searchQuery != null && searchQuery!.isNotEmpty) 'q': searchQuery,\n"
        code += "      if (sortBy != null) 'sort_by': sortBy,\n"
        code += "      if (sortBy != null) 'sort_order': sortOrder.value,\n"
        code += "      ...filters,\n"
        code += "      if (dateRange != null) ...{\n"
        code += "        'start_date': dateRange!.startDate.toIso8601String(),\n"
        code += "        'end_date': dateRange!.endDate.toIso8601String(),\n"
        code += "      },\n"
        code += "    };\n"
        code += "  }\n\n"
        
        code += "  FilterModel clear() => const FilterModel();\n"
        code += "}\n\n"
        
        code += "/// Sort order enum\n"
        code += "enum SortOrder {\n"
        code += "  ascending('asc'),\n"
        code += "  descending('desc');\n\n"
        code += "  const SortOrder(this.value);\n"
        code += "  final String value;\n"
        code += "}\n"
        
        return code
    
    def generate_all_models(self) -> dict:
        """Generate all common model files"""
        return {
            "api_response.dart": self.generate_api_response_model(),
            "result.dart": self.generate_result_model(),
            "loading_state.dart": self.generate_loading_state_model(),
            "form_state.dart": self.generate_form_state_model(),
            "date_range.dart": self.generate_date_range_model(),
            "filter_model.dart": self.generate_filter_model(),
        }
