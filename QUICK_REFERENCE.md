# 🎯 Quick Reference Card

## Launch Generator

```bash
# Windows
run_generator.bat

# Mac/Linux
./run_generator.sh

# Or directly
python flutter_clean_arch_generator.py
```

## Workflow Steps

1. **📁 Basic Setup** → Select project + Enter feature name
2. **🏗️ Entity & Fields** → Add fields or parse code
3. **⚙️ Options** → Choose packages
4. **👁️ Preview** → Review generated code
5. **✨ Generate** → Create files

## Field Syntax

```dart
// In code parser
final String name;           // Required field
final String? bio;           // Nullable field
final int age;               // Number field
final DateTime createdAt;    // Date field
final List<String> tags;     // List field
```

## Package Options

| Package  | Purpose                | When to Use                |
| -------- | ---------------------- | -------------------------- |
| Freezed  | Immutable classes      | Always recommended         |
| Dartz    | Functional programming | Error handling with Either |
| Riverpod | State management       | Always recommended         |
| Retrofit | Type-safe API client   | Large APIs, many endpoints |
| Hive     | NoSQL local storage    | Complex data caching       |

## Keyboard Shortcuts

- `Tab` - Navigate fields
- `Enter` - Add field / Execute button
- `Ctrl+Tab` - Switch tabs

## Generated Files

```
{feature}/
├── data/
│   ├── datasources/         # API + Cache
│   ├── models/              # JSON models
│   └── repositories/        # Implementation
├── domain/
│   ├── entities/            # Pure entities
│   ├── repositories/        # Interfaces
│   └── usecases/            # Business logic
├── presentation/            # UI layer
└── providers/               # Riverpod setup
```

## After Generation

```bash
# 1. Get dependencies
flutter pub get

# 2. Run code generation (if using Freezed)
flutter pub run build_runner build --delete-conflicting-outputs

# 3. Start coding your UI!
```

## Common Issues

| Issue               | Solution                       |
| ------------------- | ------------------------------ |
| Module not found    | `pip install PyYAML`           |
| Fields not parsing  | Check code format (see syntax) |
| Generation fails    | Verify path and feature name   |
| Build runner errors | Run commands in correct order  |

## Quick Templates

- **Auth** → User authentication with email, password
- **Product** → E-commerce product with price, stock
- **Blog** → Article with author, tags, content
- **Order** → Order management with items, status

## Tips

✅ Use auto-detect for project path
✅ Preview before generating
✅ Save configs for reuse
✅ Start with simple fields
✅ Use templates as starting point

## Example Feature Names

✅ Good: `user_profile`, `product_catalog`, `blog_post`
❌ Bad: `UserProfile`, `product-catalog`, `blog post`

## Need Help?

📖 Read: `COMPLETE_GUIDE.md`
📖 Package docs: `README.md`
🐛 Issues: Check troubleshooting section

---

**Quick Start**: Click "Browse" → Enter feature name → Load template → Generate!
