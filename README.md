# Flutter Clean Architecture Generator

> Full documentation is in [docs/](docs/INDEX.md).

A modern Python GUI tool for generating **complete Clean Architecture Flutter modules** from a feature name and field definitions — including entities, models, repositories, use-cases, providers, and unit tests.

## Quick Start

```bash
pip install -r requirements.txt
python flutter_clean_arch_generator.py
```

Windows one-click: double-click `run_generator.bat`

---

## Documentation

| Doc                                                  | Description           |
| ---------------------------------------------------- | --------------------- |
| [docs/README.md](docs/README.md)                     | Feature overview      |
| [docs/QUICK_START_CARD.md](docs/QUICK_START_CARD.md) | 5-step visual guide   |
| [docs/SETUP_GUIDE.md](docs/SETUP_GUIDE.md)           | Detailed walkthrough  |
| [docs/COMPLETE_GUIDE.md](docs/COMPLETE_GUIDE.md)     | Full reference        |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)         | Internal architecture |
| [docs/QUICK_REFERENCE.md](docs/QUICK_REFERENCE.md)   | Cheatsheet            |
| [docs/CHANGELOG.md](docs/CHANGELOG.md)               | Version history       |
| [docs/examples/](docs/examples/)                     | Example config files  |

---

## v3.0 Highlights

- **Fields Treeview** — tabular view with Type / Name / Nullable columns
- **JSON parsing** — paste a raw JSON object to extract fields + nested sub-classes automatically
- **Sub-class management** — add, edit, remove dependent data classes manually
- **Unit test generation** — 5 Mocktail-based test files per feature
- **Preview tree** — click any file in the tree to preview its generated content
- **Core file generation** — Dio interceptors, Pagination, Common models/widgets

---

## Features

## Installation

### Requirements

- Python 3.7 or higher
- tkinter (usually comes with Python)

### Setup

1. Navigate to the generator folder:

```bash
cd generator
```

2. Install dependencies (if any):

```bash
pip install pyyaml
```

3. Run the generator:

```bash
python flutter_clean_arch_generator.py
```

## Usage

### Basic Workflow

1. **Select Project Location**
   - Click "Browse" to select your Flutter project root
   - Or use "Detect" to auto-find the project

2. **Enter Feature Name**
   - Use snake_case (e.g., `user_profile`, `product_catalog`)

3. **Define Entity Fields**
   - **Option A**: Add fields manually using the form
   - **Option B**: Paste existing entity/model code and click "Parse Fields"
   - **Option C**: Load a quick template

4. **Configure Options**
   - Choose which packages to use (Freezed, Dartz, Riverpod, etc.)
   - Enable/disable test generation

5. **Preview**
   - Switch to the "Preview" tab to see generated code
   - Select different file types to preview

6. **Generate**
   - Click "Generate Files" to create the complete structure

### Field Types Supported

- Basic: `String`, `int`, `double`, `bool`
- Date: `DateTime`
- Lists: `List<String>`, `List<int>`, etc.
- Custom types
- Nullable fields with `?` marker

### Quick Templates

Pre-configured templates for common use cases:

- **User Authentication** - User entity with auth fields
- **Product Catalog** - Product with price, stock, images
- **Blog Post** - Article with author, tags, content
- **Order Management** - Order with items and status

You can also **load example configurations** from the `examples/` folder:

- `user_profile_config.json`
- `product_config.json`
- `blog_post_config.json`

Use the "📁 Load Config" button to quickly load and customize these examples!

### Generated Structure

```
lib/features/{feature_name}/
├── data/
│   ├── datasources/
│   │   ├── {feature}_remote_data_source.dart
│   │   └── {feature}_local_data_source.dart
│   ├── models/
│   │   ├── {feature}_model.dart
│   │   ├── {feature}_model.freezed.dart  (if Freezed enabled)
│   │   └── {feature}_model.g.dart        (if Freezed enabled)
│   └── repositories/
│       └── {feature}_repository_impl.dart
├── domain/
│   ├── entities/
│   │   ├── {feature}.dart
│   │   └── {feature}.freezed.dart        (if Freezed enabled)
│   ├── repositories/
│   │   └── {feature}_repository.dart
│   └── usecases/
│       └── get_{feature}.dart
├── presentation/
│   ├── screens/
│   └── widgets/
└── providers/
    └── {feature}_providers.dart
```

### Configuration Files

The tool saves your preferences in `generator_config.json`:

- Last used project path
- Recent projects list

You can also save/load feature configurations as JSON files for reuse.

## Package Options

### Freezed

When enabled, generates immutable data classes with:

- Copy with methods
- Equality and hashCode
- JSON serialization support

### Dartz

When enabled, uses functional programming patterns:

- `Either<L, R>` for error handling
- `Option<T>` for optional values

### Riverpod

When enabled, generates:

- Complete provider setup
- State notifiers
- Dependency injection chain

### Retrofit

When enabled, generates type-safe API clients with annotations

### Hive

When enabled, uses Hive for local caching instead of SharedPreferences

## Tips

1. **Auto-detect Project**: Use the "Detect" button to automatically find your Flutter project
2. **Parse Existing Code**: Copy your entity class and use "Parse Fields" to extract fields automatically
3. **Save Configurations**: Save commonly used configurations for quick reuse
4. **Preview First**: Always check the preview tab before generating files
5. **Run build_runner**: After generation, run:
   ```bash
   flutter pub run build_runner build --delete-conflicting-outputs
   ```

## Keyboard Shortcuts

- `Ctrl+S` - Save configuration
- `Ctrl+O` - Load configuration
- `Ctrl+G` - Generate files
- `Tab` - Navigate between fields

## Troubleshooting

### "Module not found" errors

Make sure you're in the generator directory and all files are present.

### Fields not parsing correctly

Ensure your code follows standard Dart syntax:

```dart
final String name;
final int? age;
```

### Generation fails

Check that:

1. Project path is valid
2. Feature name uses snake_case
3. At least one field is defined

## Examples

### Example 1: User Profile

```
Feature Name: user_profile
Fields:
  - String id
  - String email
  - String name
  - String? bio
  - String? avatarUrl
  - DateTime createdAt
Options: Freezed ✓, Riverpod ✓
```

### Example 2: Product

```
Feature Name: product
Fields:
  - String id
  - String title
  - String description
  - double price
  - int stock
  - List<String> images
  - String category
Options: Freezed ✓, Dartz ✓, Retrofit ✓
```

## License

This tool is part of the Flutter Clean Architecture template.

## Contributing

Feel free to enhance the generator with additional features:

- More templates
- Custom code generation patterns
- Additional package support
- UI improvements

---

**Made with ❤️ for Flutter developers**
