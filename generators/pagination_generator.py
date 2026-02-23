"""
Pagination Generator
Generates common pagination models and utilities
"""

from utils.file_utils import FileUtils


class PaginationGenerator:
    """Generates pagination-related code"""
    
    def __init__(self, pagination_type: str = "offset"):
        """
        Initialize PaginationGenerator
        
        Args:
            pagination_type: Type of pagination - 'offset', 'cursor', or 'page'
        """
        self.pagination_type = pagination_type
    
    def generate_paginated_response_model(self) -> str:
        """Generate the common PaginatedResponse model"""
        code = "import 'package:freezed_annotation/freezed_annotation.dart';\n\n"
        code += "part 'paginated_response.freezed.dart';\n"
        code += "part 'paginated_response.g.dart';\n\n"
        
        code += "/// Generic paginated response model\n"
        code += "/// Can be used for offset, cursor, or page-based pagination\n"
        code += "@Freezed(genericArgumentFactories: true)\n"
        code += "class PaginatedResponse<T> with _$PaginatedResponse<T> {\n"
        code += "  const factory PaginatedResponse({\n"
        code += "    required List<T> items,\n"
        code += "    @Default(0) int total,\n"
        code += "    @Default(true) bool hasMore,\n"
        code += "    // For cursor-based pagination\n"
        code += "    String? nextCursor,\n"
        code += "    String? previousCursor,\n"
        code += "    // For page-based pagination\n"
        code += "    @Default(1) int currentPage,\n"
        code += "    @Default(1) int totalPages,\n"
        code += "    @Default(20) int pageSize,\n"
        code += "    // For offset-based pagination\n"
        code += "    @Default(0) int offset,\n"
        code += "    @Default(20) int limit,\n"
        code += "  }) = _PaginatedResponse<T>;\n\n"
        code += "  factory PaginatedResponse.fromJson(\n"
        code += "    Map<String, dynamic> json,\n"
        code += "    T Function(Object? json) fromJsonT,\n"
        code += "  ) => _$PaginatedResponseFromJson(json, fromJsonT);\n"
        code += "}\n"
        
        return code
    
    def generate_pagination_state_model(self) -> str:
        """Generate the PaginatedState model for state management"""
        code = "import 'package:freezed_annotation/freezed_annotation.dart';\n\n"
        code += "part 'paginated_state.freezed.dart';\n\n"
        
        code += "/// Generic pagination state for use with StateNotifier\n"
        code += "@freezed\n"
        code += "class PaginatedState<T> with _$PaginatedState<T> {\n"
        code += "  const factory PaginatedState({\n"
        code += "    @Default([]) List<T> items,\n"
        code += "    @Default(false) bool isLoading,\n"
        code += "    @Default(false) bool isLoadingMore,\n"
        code += "    @Default(true) bool hasMore,\n"
        code += "    @Default(0) int total,\n"
        code += "    @Default(1) int currentPage,\n"
        code += "    int? totalPages,\n"
        code += "    Object? error,\n"
        code += "  }) = _PaginatedState<T>;\n"
        code += "}\n\n"
        
        code += "/// Extension methods for PaginatedState\n"
        code += "extension PaginatedStateX<T> on PaginatedState<T> {\n"
        code += "  /// Check if the list is empty and not loading\n"
        code += "  bool get isEmpty => items.isEmpty && !isLoading;\n\n"
        code += "  /// Check if this is the initial loading state\n"
        code += "  bool get isInitialLoading => isLoading && items.isEmpty;\n\n"
        code += "  /// Check if there's an error\n"
        code += "  bool get hasError => error != null;\n\n"
        code += "  /// Get the number of items loaded\n"
        code += "  int get itemCount => items.length;\n"
        code += "}\n"
        
        return code
    
    def generate_pagination_mixin(self) -> str:
        """Generate a mixin for pagination functionality"""
        code = "import 'package:flutter_riverpod/flutter_riverpod.dart';\n"
        code += "import 'paginated_state.dart';\n\n"
        
        code += "/// Mixin that provides common pagination functionality\n"
        code += "mixin PaginationMixin<T> on StateNotifier<PaginatedState<T>> {\n"
        code += "  /// Reset pagination state\n"
        code += "  void reset() {\n"
        code += "    state = PaginatedState<T>();\n"
        code += "  }\n\n"
        
        code += "  /// Set loading state\n"
        code += "  void setLoading() {\n"
        code += "    state = state.copyWith(isLoading: true, error: null);\n"
        code += "  }\n\n"
        
        code += "  /// Set loading more state\n"
        code += "  void setLoadingMore() {\n"
        code += "    state = state.copyWith(isLoadingMore: true, error: null);\n"
        code += "  }\n\n"
        
        code += "  /// Set error state\n"
        code += "  void setError(Object error) {\n"
        code += "    state = state.copyWith(\n"
        code += "      isLoading: false,\n"
        code += "      isLoadingMore: false,\n"
        code += "      error: error,\n"
        code += "    );\n"
        code += "  }\n\n"
        
        code += "  /// Update items after successful load\n"
        code += "  void setItems({\n"
        code += "    required List<T> items,\n"
        code += "    required bool hasMore,\n"
        code += "    int? total,\n"
        code += "    int? currentPage,\n"
        code += "    int? totalPages,\n"
        code += "  }) {\n"
        code += "    state = state.copyWith(\n"
        code += "      isLoading: false,\n"
        code += "      isLoadingMore: false,\n"
        code += "      items: items,\n"
        code += "      hasMore: hasMore,\n"
        code += "      total: total ?? state.total,\n"
        code += "      currentPage: currentPage ?? state.currentPage,\n"
        code += "      totalPages: totalPages ?? state.totalPages,\n"
        code += "    );\n"
        code += "  }\n\n"
        
        code += "  /// Append items after loading more\n"
        code += "  void appendItems({\n"
        code += "    required List<T> items,\n"
        code += "    required bool hasMore,\n"
        code += "    int? currentPage,\n"
        code += "  }) {\n"
        code += "    state = state.copyWith(\n"
        code += "      isLoadingMore: false,\n"
        code += "      items: [...state.items, ...items],\n"
        code += "      hasMore: hasMore,\n"
        code += "      currentPage: currentPage ?? state.currentPage,\n"
        code += "    );\n"
        code += "  }\n"
        code += "}\n"
        
        return code
    
    def generate_pagination_widget(self) -> str:
        """Generate a reusable pagination list widget"""
        code = "import 'package:flutter/material.dart';\n"
        code += "import 'package:flutter_riverpod/flutter_riverpod.dart';\n"
        code += "import 'paginated_state.dart';\n\n"
        
        code += "/// A generic paginated list view widget\n"
        code += "class PaginatedListView<T> extends StatefulWidget {\n"
        code += "  const PaginatedListView({\n"
        code += "    super.key,\n"
        code += "    required this.state,\n"
        code += "    required this.itemBuilder,\n"
        code += "    required this.onLoadMore,\n"
        code += "    required this.onRefresh,\n"
        code += "    this.emptyWidget,\n"
        code += "    this.errorWidget,\n"
        code += "    this.loadingWidget,\n"
        code += "    this.loadingMoreWidget,\n"
        code += "    this.separatorBuilder,\n"
        code += "    this.padding,\n"
        code += "    this.physics,\n"
        code += "    this.shrinkWrap = false,\n"
        code += "  });\n\n"
        
        code += "  final PaginatedState<T> state;\n"
        code += "  final Widget Function(BuildContext context, T item, int index) itemBuilder;\n"
        code += "  final VoidCallback onLoadMore;\n"
        code += "  final Future<void> Function() onRefresh;\n"
        code += "  final Widget? emptyWidget;\n"
        code += "  final Widget Function(Object error)? errorWidget;\n"
        code += "  final Widget? loadingWidget;\n"
        code += "  final Widget? loadingMoreWidget;\n"
        code += "  final Widget Function(BuildContext, int)? separatorBuilder;\n"
        code += "  final EdgeInsetsGeometry? padding;\n"
        code += "  final ScrollPhysics? physics;\n"
        code += "  final bool shrinkWrap;\n\n"
        
        code += "  @override\n"
        code += "  State<PaginatedListView<T>> createState() => _PaginatedListViewState<T>();\n"
        code += "}\n\n"
        
        code += "class _PaginatedListViewState<T> extends State<PaginatedListView<T>> {\n"
        code += "  final _scrollController = ScrollController();\n\n"
        
        code += "  @override\n"
        code += "  void initState() {\n"
        code += "    super.initState();\n"
        code += "    _scrollController.addListener(_onScroll);\n"
        code += "  }\n\n"
        
        code += "  @override\n"
        code += "  void dispose() {\n"
        code += "    _scrollController.removeListener(_onScroll);\n"
        code += "    _scrollController.dispose();\n"
        code += "    super.dispose();\n"
        code += "  }\n\n"
        
        code += "  void _onScroll() {\n"
        code += "    if (_isBottom && widget.state.hasMore && !widget.state.isLoadingMore) {\n"
        code += "      widget.onLoadMore();\n"
        code += "    }\n"
        code += "  }\n\n"
        
        code += "  bool get _isBottom {\n"
        code += "    if (!_scrollController.hasClients) return false;\n"
        code += "    final maxScroll = _scrollController.position.maxScrollExtent;\n"
        code += "    final currentScroll = _scrollController.offset;\n"
        code += "    return currentScroll >= (maxScroll * 0.9);\n"
        code += "  }\n\n"
        
        code += "  @override\n"
        code += "  Widget build(BuildContext context) {\n"
        code += "    final state = widget.state;\n\n"
        
        code += "    // Initial loading state\n"
        code += "    if (state.isInitialLoading) {\n"
        code += "      return widget.loadingWidget ??\n"
        code += "          const Center(child: CircularProgressIndicator());\n"
        code += "    }\n\n"
        
        code += "    // Error state\n"
        code += "    if (state.hasError && state.items.isEmpty) {\n"
        code += "      return widget.errorWidget?.call(state.error!) ??\n"
        code += "          Center(\n"
        code += "            child: Column(\n"
        code += "              mainAxisAlignment: MainAxisAlignment.center,\n"
        code += "              children: [\n"
        code += "                Text('Error: \\${state.error}'),\n"
        code += "                const SizedBox(height: 16),\n"
        code += "                ElevatedButton(\n"
        code += "                  onPressed: widget.onRefresh,\n"
        code += "                  child: const Text('Retry'),\n"
        code += "                ),\n"
        code += "              ],\n"
        code += "            ),\n"
        code += "          );\n"
        code += "    }\n\n"
        
        code += "    // Empty state\n"
        code += "    if (state.isEmpty) {\n"
        code += "      return widget.emptyWidget ?? const Center(child: Text('No items found'));\n"
        code += "    }\n\n"
        
        code += "    // List with items\n"
        code += "    return RefreshIndicator(\n"
        code += "      onRefresh: widget.onRefresh,\n"
        code += "      child: ListView.separated(\n"
        code += "        controller: _scrollController,\n"
        code += "        padding: widget.padding,\n"
        code += "        physics: widget.physics ?? const AlwaysScrollableScrollPhysics(),\n"
        code += "        shrinkWrap: widget.shrinkWrap,\n"
        code += "        itemCount: state.items.length + (state.isLoadingMore ? 1 : 0),\n"
        code += "        separatorBuilder: widget.separatorBuilder ??\n"
        code += "            (_, __) => const SizedBox(height: 8),\n"
        code += "        itemBuilder: (context, index) {\n"
        code += "          // Loading more indicator\n"
        code += "          if (index >= state.items.length) {\n"
        code += "            return widget.loadingMoreWidget ??\n"
        code += "                const Padding(\n"
        code += "                  padding: EdgeInsets.all(16),\n"
        code += "                  child: Center(child: CircularProgressIndicator()),\n"
        code += "                );\n"
        code += "          }\n"
        code += "          return widget.itemBuilder(context, state.items[index], index);\n"
        code += "        },\n"
        code += "      ),\n"
        code += "    );\n"
        code += "  }\n"
        code += "}\n"
        
        return code
    
    def generate_all_pagination_files(self) -> dict:
        """Generate all pagination-related files"""
        return {
            "paginated_response.dart": self.generate_paginated_response_model(),
            "paginated_state.dart": self.generate_pagination_state_model(),
            "pagination_mixin.dart": self.generate_pagination_mixin(),
            "paginated_list_view.dart": self.generate_pagination_widget(),
        }
