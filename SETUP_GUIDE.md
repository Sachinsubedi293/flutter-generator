# Complete Setup and First Use Guide

This guide will walk you through setting up and using the Flutter Clean Architecture Generator for the first time.

## 📋 Prerequisites

### 1. Python Installation

**Windows:**

1. Download Python from [python.org](https://www.python.org/downloads/)
2. Run the installer
3. ✅ **IMPORTANT**: Check "Add Python to PATH"
4. Click "Install Now"
5. Verify installation:
   ```powershell
   python --version
   ```

**macOS:**

```bash
# Using Homebrew
brew install python3

# Verify
python3 --version
```

**Linux (Ubuntu/Debian):**

```bash
sudo apt update
sudo apt install python3 python3-pip python3-tk

# Verify
python3 --version
```

### 2. Flutter Project

You should have an existing Flutter project or the clean architecture template.

## 🚀 Installation Steps

### Step 1: Navigate to Generator Folder

```bash
# From the template root
cd generator
```

### Step 2: Install Dependencies

```bash
# Windows
pip install -r requirements.txt

# macOS/Linux
pip3 install -r requirements.txt
```

This will install:

- PyYAML (for configuration management)

### Step 3: Verify Installation

```bash
# Windows
python flutter_clean_arch_generator.py --help

# macOS/Linux
python3 flutter_clean_arch_generator.py
```

If you see the GUI window open, installation was successful! ✅

## 🎯 First Use: Creating Your First Feature

### Example 1: Simple User Profile Feature

Let's create a user profile feature step by step.

#### 1. Launch the Generator

**Windows:**

- Double-click `run_generator.bat`

**macOS/Linux:**

```bash
chmod +x run_generator.sh
./run_generator.sh
```

**Or directly:**

```bash
python flutter_clean_arch_generator.py
```

#### 2. Configure Basic Settings (Tab 1)

1. **Project Path**: Click "📁 Browse" and select your Flutter project root
   - The folder containing `pubspec.yaml`
2. **Feature Name**: Enter `user_profile`

   - Always use snake_case
   - Examples: `user_profile`, `product_catalog`, `blog_post`

3. **Detect Packages** (Optional): Click "🔍 Detect" to auto-read from pubspec.yaml

#### 3. Add Entity Fields (Tab 2)

**Option A: Manual Entry**

Click "+ Add Field" for each field:

| Field Type | Field Name | Nullable |
| ---------- | ---------- | -------- |
| String     | id         | ❌       |
| String     | email      | ❌       |
| String     | name       | ❌       |
| String     | bio        | ✅       |
| String     | avatarUrl  | ✅       |
| DateTime   | createdAt  | ❌       |
| bool       | isVerified | ❌       |

**Option B: Use Quick Template**

1. Click "📋 Quick Templates"
2. Select "User Authentication"
3. Click "Load"
4. Modify as needed

**Option C: Load Example Config**

1. Click "📁 Load Config"
2. Navigate to `examples/user_profile_config.json`
3. Click "Open"
4. Update the `base_path` to your project location

**Option D: Parse Existing Code**

If you have an existing entity:

```dart
class User {
  final String id;
  final String email;
  final String name;
  final String? bio;
  final String? avatarUrl;
  final DateTime createdAt;
  final bool isVerified;
}
```

1. Paste the code into the text area
2. Click "🔍 Parse Fields"
3. Fields are automatically extracted!

#### 4. Configure Options (Tab 3)

Enable packages based on your project:

- ✅ **Freezed**: For immutable models with code generation
- ✅ **Dartz**: For functional error handling (Either<Failure, Success>)
- ✅ **Riverpod**: For state management providers
- ⬜ **Retrofit**: For type-safe REST API (if using REST API)
- ✅ **Hive**: For local caching (if needed)
- ⬜ **Generate Tests**: Unit tests (coming soon)

#### 5. Preview Code (Tab 4)

1. Switch to "4. Preview" tab
2. Select file type from dropdown:

   - Entity
   - Model
   - Repository
   - Repository Implementation
   - UseCase
   - Provider
   - Data Sources

3. Review the generated code
4. Verify it matches your expectations

#### 6. Generate Files

1. Click "✨ Generate Files"
2. Wait for success message
3. Check your project structure:

```
lib/features/user_profile/
├── data/
│   ├── datasources/
│   │   ├── user_profile_remote_data_source.dart
│   │   └── user_profile_local_data_source.dart
│   ├── models/
│   │   └── user_profile_model.dart
│   └── repositories/
│       └── user_profile_repository_impl.dart
├── domain/
│   ├── entities/
│   │   └── user_profile.dart
│   ├── repositories/
│   │   └── user_profile_repository.dart
│   └── usecases/
│       ├── get_user_profile.dart
│       ├── create_user_profile.dart
│       ├── update_user_profile.dart
│       └── delete_user_profile.dart
└── presentation/
    └── providers/
        └── user_profile_provider.dart
```

#### 7. Run Code Generation (if using Freezed)

```bash
flutter pub run build_runner build --delete-conflicting-outputs
```

This generates `.freezed.dart` and `.g.dart` files.

## 📚 Example 2: E-commerce Product Feature

### Quick Method: Load Example Config

1. Click "📁 Load Config"
2. Select `examples/product_config.json`
3. Update the base path to your project
4. Review the 12 pre-configured fields:
   - id, name, description
   - price, discountPrice
   - stock, imageUrls
   - category, brand
   - isAvailable, createdAt, viewCount
5. Click "✨ Generate Files"

### Custom Method: Build Your Own

1. Feature name: `product`
2. Add fields:
   - String id (required)
   - String name (required)
   - String description (required)
   - double price (required)
   - double discountPrice (nullable)
   - int stock (required)
   - List<String> imageUrls (required)
   - String category (required)
   - bool isAvailable (required)
3. Enable Freezed, Dartz, Riverpod, Retrofit
4. Generate!

## 🔄 Saving Configuration for Reuse

After setting up a feature configuration you like:

1. Click "💾 Save Config"
2. Choose a location
3. Name it descriptively (e.g., `my_user_feature.json`)
4. Next time, load it with "📁 Load Config"

## 🎨 Integrating with Your UI

After generation, create presentation layer:

```dart
// lib/features/user_profile/presentation/pages/user_profile_page.dart
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../providers/user_profile_provider.dart';

class UserProfilePage extends ConsumerWidget {
  const UserProfilePage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final userProfileState = ref.watch(userProfileProvider);

    return Scaffold(
      appBar: AppBar(title: const Text('User Profile')),
      body: userProfileState.when(
        data: (profile) => Column(
          children: [
            Text(profile.name),
            Text(profile.email),
            if (profile.bio != null) Text(profile.bio!),
          ],
        ),
        loading: () => const CircularProgressIndicator(),
        error: (error, _) => Text('Error: $error'),
      ),
    );
  }
}
```

## 🛠️ Common Issues & Solutions

### Issue 1: "Python not found"

**Solution**: Add Python to PATH or use full path:

```bash
C:\Python39\python.exe flutter_clean_arch_generator.py
```

### Issue 2: "No module named 'yaml'"

**Solution**: Install dependencies:

```bash
pip install pyyaml
```

### Issue 3: Generator window doesn't open

**Solution**: Check Python has tkinter:

```bash
# Windows
pip install tk

# Linux
sudo apt-get install python3-tk
```

### Issue 4: Generated files have errors

**Solution**: Run build_runner:

```bash
flutter pub run build_runner build --delete-conflicting-outputs
```

### Issue 5: Can't find pubspec.yaml

**Solution**: Make sure you select the project root folder, not a subfolder.

## 📁 Understanding Generated Code

### Entity (Domain Layer)

```dart
// Pure business object, no dependencies
class UserProfile {
  final String id;
  final String email;
  final String name;
  final String? bio;

  const UserProfile({...});
}
```

### Model (Data Layer)

```dart
// Extends entity, adds JSON serialization
class UserProfileModel extends UserProfile {
  const UserProfileModel({...}) : super(...);

  factory UserProfileModel.fromJson(Map<String, dynamic> json) {...}
  Map<String, dynamic> toJson() {...}
}
```

### Repository Interface (Domain)

```dart
// Abstract contract
abstract class UserProfileRepository {
  Future<Either<Failure, UserProfile>> getUserProfile(String id);
  Future<Either<Failure, UserProfile>> createUserProfile(UserProfile profile);
}
```

### Repository Implementation (Data)

```dart
// Concrete implementation using data sources
class UserProfileRepositoryImpl implements UserProfileRepository {
  final UserProfileRemoteDataSource remoteDataSource;
  final UserProfileLocalDataSource localDataSource;

  @override
  Future<Either<Failure, UserProfile>> getUserProfile(String id) async {
    try {
      final model = await remoteDataSource.getUserProfile(id);
      await localDataSource.cacheUserProfile(model);
      return Right(model);
    } catch (e) {
      return Left(ServerFailure());
    }
  }
}
```

### UseCase (Domain)

```dart
// Single responsibility action
class GetUserProfile {
  final UserProfileRepository repository;

  Future<Either<Failure, UserProfile>> call(String id) {
    return repository.getUserProfile(id);
  }
}
```

### Provider (Presentation)

```dart
// Riverpod state management
final userProfileProvider = StateNotifierProvider<UserProfileNotifier, AsyncValue<UserProfile>>((ref) {
  return UserProfileNotifier(ref.read(getUserProfileUseCaseProvider));
});

class UserProfileNotifier extends StateNotifier<AsyncValue<UserProfile>> {
  final GetUserProfile getUserProfile;

  UserProfileNotifier(this.getUserProfile) : super(const AsyncValue.loading());

  Future<void> fetchUserProfile(String id) async {
    state = const AsyncValue.loading();
    final result = await getUserProfile(id);
    state = result.fold(
      (failure) => AsyncValue.error(failure, StackTrace.current),
      (profile) => AsyncValue.data(profile),
    );
  }
}
```

## 🎓 Next Steps

1. **Learn the Architecture**: Read `COMPLETE_GUIDE.md` for deep dive
2. **Explore Examples**: Check `examples/` folder for more configs
3. **Create Custom Templates**: Save your common configurations
4. **Integrate UI**: Build presentation pages using generated providers
5. **Write Tests**: Use generated structure as foundation
6. **Extend**: Modify generated code to fit specific needs

## 📖 Additional Resources

- **Quick Reference**: See `QUICK_REFERENCE.md` for command cheat sheet
- **Architecture Guide**: Read `ARCHITECTURE.md` for visual diagrams
- **Changelog**: Check `CHANGELOG.md` for latest features
- **Project README**: See `../README.md` for template overview

## 💡 Pro Tips

1. **Start Simple**: Begin with basic features before complex ones
2. **Use Templates**: Leverage quick templates for common patterns
3. **Save Configs**: Save successful configurations for reuse
4. **Version Control**: Commit generated files to track changes
5. **Customize**: Generated code is a starting point, modify as needed
6. **Code Generation**: Always run build_runner after generation if using Freezed
7. **Consistency**: Use same naming conventions across features

## 🤝 Getting Help

If you encounter issues:

1. Check this guide's troubleshooting section
2. Review the example configurations
3. Verify all dependencies are installed
4. Check that Flutter project structure is correct
5. Ensure pubspec.yaml has required packages

## 🎉 Success Checklist

After completing your first feature generation:

- [ ] Generator launches without errors
- [ ] Project path is correctly selected
- [ ] Feature name follows snake_case convention
- [ ] All required fields are added
- [ ] Package options match your project
- [ ] Generated code appears in preview
- [ ] Files are created in correct locations
- [ ] Build runner executes successfully (if using Freezed)
- [ ] No compilation errors in Flutter project
- [ ] Feature structure follows clean architecture

**Congratulations!** You're now ready to rapidly generate clean architecture features! 🚀

---

**Need more help?** Check the other documentation files or review the example configurations in the `examples/` folder.
