# 🚀 Flutter Clean Architecture Generator - Complete Guide

## Overview

This is a comprehensive Python-based GUI tool for generating Flutter clean architecture features. It provides a modern, user-friendly interface to create complete feature structures with entity, model, repository, use case, and provider files.

## ✨ Features

### Modern User Interface

- 📱 **Tabbed Interface** - Organized workflow across multiple tabs
- 🎨 **Modern Theme** - Professional look with Indigo and Emerald colors
- 👁️ **Live Preview** - See generated code before creating files
- 💾 **Save/Load Configs** - Reuse configurations across projects

### Smart Code Generation

- 🏗️ **Complete Structure** - Generates all layers: data, domain, presentation
- 📝 **Field Parsing** - Extract fields from existing entity/model code
- 🎯 **Type-Safe** - Proper type handling with nullable support
- 🔄 **Package Integration** - Freezed, Dartz, Riverpod, Retrofit, Hive

### Quick Templates

- 👤 **User Authentication** - Pre-configured auth feature
- 🛍️ **Product Catalog** - E-commerce product structure
- 📝 **Blog Post** - Content management feature
- 📦 **Order Management** - Order processing feature

## 📦 Installation

### Prerequisites

1. **Python 3.7+** installed on your system
2. **Flutter project** with clean architecture structure

### Setup Steps

#### Windows

```powershell
# Navigate to generator folder
cd generator

# Install dependencies
pip install -r requirements.txt

# Run the generator
python flutter_clean_arch_generator.py

# Or use the launcher
run_generator.bat
```

#### macOS/Linux

```bash
# Navigate to generator folder
cd generator

# Install dependencies
pip3 install -r requirements.txt

# Make launcher executable
chmod +x run_generator.sh

# Run the generator
./run_generator.sh
```

## 🎯 Usage Guide

### Step 1: Basic Setup Tab

1. **Select Project Location**

   - Click "📂 Browse" to select your Flutter project root
   - Or click "🔍 Detect" to auto-find the project from current directory
   - The path should point to the folder containing `pubspec.yaml`

2. **Enter Feature Name**

   - Use snake_case format (e.g., `user_profile`, `product_catalog`)
   - This will be used to generate all file and class names

3. **Quick Templates** (Optional)
   - Click any template button to load predefined fields
   - Available templates:
     - User Authentication
     - Product Catalog
     - Blog Post
     - Order Management

### Step 2: Entity & Fields Tab

#### Option A: Add Fields Manually

1. Select field type from dropdown:

   - Basic types: `String`, `int`, `double`, `bool`
   - Date: `DateTime`
   - Lists: `List<String>`, `List<int>`
   - Custom types

2. Enter field name (camelCase)

3. Check "Nullable (?)" if the field is optional

4. Click "➕ Add Field"

#### Option B: Parse from Code

1. Paste your existing entity or model code in the text area:

   ```dart
   class User {
     final String id;
     final String email;
     final String name;
     final String? photoUrl;
     final DateTime createdAt;
     final bool isActive;
   }
   ```

2. Click "🔍 Parse Fields"

3. Fields will be automatically extracted and added to the list

#### Field Management

- **Remove Field**: Select a field and click "🗑️ Remove"
- **Clear All**: Click "🔄 Clear All" to start over
- **Load Example**: Click "📋 Load Example" to see sample code

### Step 3: Options Tab

#### Package Dependencies

Choose which packages to use:

- ✨ **Freezed** - Immutable classes with copy-with, equality
- 🎯 **Dartz** - Functional programming with Either and Option
- 🔄 **Riverpod** - State management providers
- 🌐 **Retrofit** - Type-safe REST client
- 💾 **Hive** - Local storage (alternative: SharedPreferences)

#### Generation Options

- 🧪 **Generate Unit Tests** - Create test structure (coming soon)

#### File Structure Preview

Click "🔄 Update Preview" to see the folder structure that will be created.

### Step 4: Preview Tab

1. Select file type from dropdown:

   - Entity
   - Model
   - Repository
   - Repository Impl
   - UseCase
   - Providers

2. Click "🔄 Refresh" to generate preview

3. Review the code that will be created

### Step 5: Generate Files

1. Review all settings

2. Click "✨ Generate Files"

3. Confirm the success message

4. Run build_runner if using Freezed:
   ```bash
   flutter pub run build_runner build --delete-conflicting-outputs
   ```

## 📁 Generated Structure

```
lib/features/{feature_name}/
├── data/
│   ├── datasources/
│   │   ├── {feature}_remote_data_source.dart      # API calls
│   │   └── {feature}_local_data_source.dart       # Local cache
│   ├── models/
│   │   ├── {feature}_model.dart                   # DTO with JSON
│   │   ├── {feature}_model.freezed.dart           # (if Freezed)
│   │   └── {feature}_model.g.dart                 # (if Freezed)
│   └── repositories/
│       └── {feature}_repository_impl.dart         # Repository logic
├── domain/
│   ├── entities/
│   │   ├── {feature}.dart                         # Pure entity
│   │   └── {feature}.freezed.dart                 # (if Freezed)
│   ├── repositories/
│   │   └── {feature}_repository.dart              # Repository interface
│   └── usecases/
│       └── get_{feature}.dart                     # Business logic
├── presentation/
│   ├── screens/                                   # UI screens
│   └── widgets/                                   # Custom widgets
└── providers/
    └── {feature}_providers.dart                   # Riverpod setup
```

## 🎨 Generated Files Explained

### Entity (`domain/entities/{feature}.dart`)

- Pure Dart class
- No dependencies on frameworks
- Represents business object
- Immutable with Freezed (optional)

### Model (`data/models/{feature}_model.dart`)

- Data Transfer Object (DTO)
- JSON serialization
- Maps to/from Entity
- Used in data layer only

### Repository Interface (`domain/repositories/{feature}_repository.dart`)

- Abstract contract
- Defines data operations
- Returns Either<Failure, Data> (if Dartz enabled)

### Repository Implementation (`data/repositories/{feature}_repository_impl.dart`)

- Implements repository interface
- Coordinates remote and local data sources
- Handles errors and caching
- Maps models to entities

### Remote Data Source (`data/datasources/{feature}_remote_data_source.dart`)

- API calls with Dio
- Retrofit annotations (if enabled)
- Handles network requests
- Returns models

### Local Data Source (`data/datasources/{feature}_local_data_source.dart`)

- Local caching with Hive or SharedPreferences
- CRUD operations for cache
- Returns models

### Use Case (`domain/usecases/get_{feature}.dart`)

- Single responsibility
- Business logic
- Calls repository
- Can be tested independently

### Providers (`providers/{feature}_providers.dart`)

- Riverpod provider setup
- Dependency injection
- State management
- Includes state notifier

## 💡 Best Practices

### Naming Conventions

- **Feature names**: Use snake_case (e.g., `user_profile`)
- **Field names**: Use camelCase (e.g., `firstName`)
- **Class names**: Auto-converted to PascalCase (e.g., `UserProfile`)

### Field Types

```dart
// Supported types
String, int, double, bool, DateTime
List<String>, List<int>, List<double>

// Nullable fields
String? optionalField

// Custom types
UserRole customType
```

### When to Use Each Package

- **Freezed**: When you need immutable data classes with copy-with
- **Dartz**: When you want functional error handling
- **Riverpod**: For reactive state management (recommended)
- **Retrofit**: For large APIs with many endpoints
- **Hive**: For complex local data structures

## 🔧 Configuration Files

### Saving Configuration

1. Click "💾 Save Config"
2. Choose location and filename
3. Saves all settings and fields as JSON

### Loading Configuration

1. Click "📁 Load Config"
2. Select a saved JSON file
3. All settings and fields are restored

### Config File Format

```json
{
  "feature_name": "user_profile",
  "base_path": "/path/to/project",
  "use_freezed": true,
  "use_dartz": true,
  "use_riverpod": true,
  "use_retrofit": false,
  "use_hive": true,
  "generate_tests": false,
  "fields": [
    ["String", "id", false],
    ["String", "email", false],
    ["String", "name", false],
    ["String", "photoUrl", true]
  ]
}
```

## 🐛 Troubleshooting

### Common Issues

#### 1. "Module not found" Error

**Solution**: Install dependencies

```bash
pip install PyYAML
```

#### 2. Fields Not Parsing

**Solution**: Ensure code follows this format:

```dart
final Type fieldName;
final Type? nullableField;
```

#### 3. Generation Fails

**Checklist**:

- ✅ Valid project path with `lib/features/` folder
- ✅ Feature name in snake_case
- ✅ At least one field defined
- ✅ Write permissions in project folder

#### 4. Build Runner Errors

**Solution**: After generation, run:

```bash
flutter pub get
flutter pub run build_runner build --delete-conflicting-outputs
```

### Tips

1. **Use Auto-detect**: Let the tool find your Flutter project automatically
2. **Preview First**: Always check the preview tab before generating
3. **Start Simple**: Begin with basic types, add complex types later
4. **Save Templates**: Save frequently used configurations
5. **Check Imports**: Verify imports in generated files match your project structure

## 🚀 Advanced Usage

### Custom Templates

Create your own templates by:

1. Configure fields manually
2. Save as JSON config
3. Load when needed

### Batch Generation

Generate multiple features:

1. Generate first feature
2. Load next configuration
3. Generate again
4. Repeat as needed

### Integration with CI/CD

Use the config files in your CI/CD pipeline:

```bash
python flutter_clean_arch_generator.py --config my_feature.json --auto-generate
```

## 📚 Examples

### Example 1: User Authentication

```
Feature: user_authentication
Fields:
  - String id
  - String email
  - String password (encrypted)
  - String? phoneNumber
  - DateTime lastLogin
  - bool isVerified
Packages: Freezed, Dartz, Riverpod, Hive
```

### Example 2: Product Catalog

```
Feature: product
Fields:
  - String id
  - String name
  - String description
  - double price
  - double? discountPrice
  - int stock
  - List<String> imageUrls
  - String category
  - bool isAvailable
Packages: Freezed, Retrofit, Riverpod
```

### Example 3: Social Media Post

```
Feature: post
Fields:
  - String id
  - String authorId
  - String content
  - List<String> imageUrls
  - int likeCount
  - int commentCount
  - DateTime createdAt
  - bool isEdited
Packages: All enabled
```

## 🎓 Learning Resources

### Clean Architecture

- [Flutter Clean Architecture Guide](https://resocoder.com/flutter-clean-architecture)
- [Uncle Bob's Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)

### Packages

- [Freezed Documentation](https://pub.dev/packages/freezed)
- [Dartz Documentation](https://pub.dev/packages/dartz)
- [Riverpod Documentation](https://riverpod.dev)
- [Retrofit Documentation](https://pub.dev/packages/retrofit)

## 📄 License

This generator is part of the Flutter Clean Architecture Template.

## 🤝 Contributing

Suggestions for improvements:

1. Additional templates
2. More package integrations
3. Test file generation
4. Screen generation
5. Custom code templates

---

**Happy Coding! 🎉**

For issues or questions, please refer to the main template README.
