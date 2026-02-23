# 🚀 Quick Start Card - Flutter Clean Architecture Generator

```
╔════════════════════════════════════════════════════════════════════════════╗
║                   FLUTTER CLEAN ARCHITECTURE GENERATOR                     ║
║                         Quick Reference Card                               ║
╚════════════════════════════════════════════════════════════════════════════╝

┌─ INSTALLATION ──────────────────────────────────────────────────────────────┐
│                                                                             │
│  1. Navigate to generator folder:                                          │
│     cd generator                                                            │
│                                                                             │
│  2. Install dependencies:                                                  │
│     pip install -r requirements.txt                                        │
│                                                                             │
│  3. Run the generator:                                                     │
│     Windows:      Double-click run_generator.bat                           │
│     Mac/Linux:    ./run_generator.sh                                       │
│     Direct:       python flutter_clean_arch_generator.py                   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─ 5-STEP WORKFLOW ───────────────────────────────────────────────────────────┐
│                                                                             │
│  STEP 1: Select Project                                                    │
│  ├─ Click "📁 Browse" button                                               │
│  └─ Select your Flutter project root (folder with pubspec.yaml)           │
│                                                                             │
│  STEP 2: Name Your Feature                                                │
│  ├─ Enter name in snake_case                                               │
│  └─ Examples: user_profile, product_catalog, blog_post                     │
│                                                                             │
│  STEP 3: Add Fields (Choose ONE method)                                   │
│  ├─ A) Manual: Click "+ Add Field" for each field                         │
│  ├─ B) Parse: Paste existing code, click "🔍 Parse Fields"                │
│  ├─ C) Template: Click "📋 Quick Templates", select one                   │
│  └─ D) Config: Click "📁 Load Config", select from examples/              │
│                                                                             │
│  STEP 4: Configure Packages                                               │
│  ├─ Switch to "3. Options & Settings" tab                                 │
│  └─ Check boxes for packages you use                                       │
│                                                                             │
│  STEP 5: Generate                                                          │
│  ├─ Switch to "4. Preview" tab (optional)                                 │
│  ├─ Review generated code                                                  │
│  └─ Click "✨ Generate Files"                                              │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─ FIELD TYPES ───────────────────────────────────────────────────────────────┐
│                                                                             │
│  Basic Types:        String, int, double, bool                             │
│  Date/Time:          DateTime                                              │
│  Collections:        List<String>, List<int>, List<Product>                │
│  Custom Types:       User, Product, Category, etc.                         │
│  Nullable:           Add "?" or check nullable checkbox                    │
│                                                                             │
│  Examples:                                                                  │
│    String name              → Required string                              │
│    String? bio              → Optional string                              │
│    List<String> tags        → List of strings                              │
│    DateTime createdAt       → Date/time field                              │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─ PACKAGE OPTIONS ───────────────────────────────────────────────────────────┐
│                                                                             │
│  ☑ Freezed     → Immutable models + code generation                        │
│  ☑ Dartz       → Either<Failure, Success> error handling                   │
│  ☑ Riverpod    → State management with providers                           │
│  ☑ Retrofit    → Type-safe REST API client                                 │
│  ☑ Hive        → Local database/caching                                    │
│  ☐ Tests       → Unit test generation (coming soon)                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─ GENERATED STRUCTURE ───────────────────────────────────────────────────────┐
│                                                                             │
│  lib/features/{feature_name}/                                              │
│  │                                                                          │
│  ├── data/                                                                 │
│  │   ├── datasources/                                                      │
│  │   │   ├── {feature}_remote_data_source.dart                             │
│  │   │   └── {feature}_local_data_source.dart                              │
│  │   ├── models/                                                           │
│  │   │   └── {feature}_model.dart                                          │
│  │   └── repositories/                                                     │
│  │       └── {feature}_repository_impl.dart                                │
│  │                                                                          │
│  ├── domain/                                                               │
│  │   ├── entities/                                                         │
│  │   │   └── {feature}.dart                                                │
│  │   ├── repositories/                                                     │
│  │   │   └── {feature}_repository.dart                                     │
│  │   └── usecases/                                                         │
│  │       ├── get_{feature}.dart                                            │
│  │       ├── create_{feature}.dart                                         │
│  │       ├── update_{feature}.dart                                         │
│  │       └── delete_{feature}.dart                                         │
│  │                                                                          │
│  └── presentation/                                                         │
│      └── providers/                                                        │
│          └── {feature}_provider.dart                                       │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─ AFTER GENERATION ──────────────────────────────────────────────────────────┐
│                                                                             │
│  If using Freezed, run code generation:                                   │
│                                                                             │
│    flutter pub run build_runner build --delete-conflicting-outputs         │
│                                                                             │
│  This creates .freezed.dart and .g.dart files                              │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─ EXAMPLE CONFIGS ───────────────────────────────────────────────────────────┐
│                                                                             │
│  Located in: generator/examples/                                           │
│                                                                             │
│  📄 user_profile_config.json    → User management feature                  │
│  📄 product_config.json          → E-commerce product                      │
│  📄 blog_post_config.json        → Blog/content management                 │
│                                                                             │
│  Load with "📁 Load Config" button, update base_path, generate!           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─ QUICK TEMPLATES ───────────────────────────────────────────────────────────┐
│                                                                             │
│  Available in the app via "📋 Quick Templates" button:                    │
│                                                                             │
│  👤 User Authentication    → id, email, password, tokens                   │
│  📦 Product Catalog        → id, name, price, stock, images                │
│  📝 Blog Post              → title, content, author, tags                  │
│  🛒 Order Management       → id, items, total, status                      │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─ TIPS & TRICKS ─────────────────────────────────────────────────────────────┐
│                                                                             │
│  ✓ Always use snake_case for feature names                                │
│  ✓ Use camelCase for field names                                          │
│  ✓ Save configs for features you create often                             │
│  ✓ Preview code before generating                                         │
│  ✓ Use "Detect" to auto-read pubspec.yaml packages                        │
│  ✓ Paste existing code to quickly extract fields                          │
│  ✓ Start with templates, then customize                                   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─ TROUBLESHOOTING ───────────────────────────────────────────────────────────┐
│                                                                             │
│  Problem: "Python not found"                                               │
│  Solution: Install Python 3.7+ or add to PATH                             │
│                                                                             │
│  Problem: "No module named 'yaml'"                                         │
│  Solution: pip install pyyaml                                              │
│                                                                             │
│  Problem: Generated files have errors                                      │
│  Solution: Run build_runner command above                                  │
│                                                                             │
│  Problem: Window doesn't open                                              │
│  Solution: Install tkinter (python3-tk on Linux)                          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─ KEYBOARD SHORTCUTS ────────────────────────────────────────────────────────┐
│                                                                             │
│  No built-in shortcuts yet, but you can:                                  │
│  • Tab between fields                                                      │
│  • Enter to submit forms                                                   │
│  • Use mouse to navigate tabs                                              │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─ DOCUMENTATION ─────────────────────────────────────────────────────────────┐
│                                                                             │
│  📖 README.md              → Overview and features                          │
│  📖 SETUP_GUIDE.md         → Complete setup walkthrough                    │
│  📖 COMPLETE_GUIDE.md      → In-depth usage guide                          │
│  📖 QUICK_REFERENCE.md     → One-page reference                            │
│  📖 ARCHITECTURE.md        → Architecture diagrams                          │
│  📖 CHANGELOG.md           → Version history                               │
│  📖 examples/README.md     → Example configurations                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

╔════════════════════════════════════════════════════════════════════════════╗
║                      HAPPY CODE GENERATING! 🚀                             ║
╚════════════════════════════════════════════════════════════════════════════╝
```

## Print-Friendly Version

### 3-Step Quick Start

**1. INSTALL & RUN**

```bash
cd generator
pip install -r requirements.txt
python flutter_clean_arch_generator.py
```

**2. CONFIGURE**

- Select project path
- Enter feature name (snake_case)
- Add fields or load template
- Choose packages

**3. GENERATE**

- Preview code (optional)
- Click "Generate Files"
- Run build_runner if using Freezed

### Common Field Patterns

**User Entity**

```
String id
String email
String name
String? avatar
DateTime createdAt
```

**Product Entity**

```
String id
String name
String description
double price
int stock
List<String> imageUrls
```

**Post Entity**

```
String id
String title
String content
String authorId
List<String> tags
DateTime publishedAt
```

### Remember

- Feature names: `snake_case`
- Field names: `camelCase`
- Optional fields: check "Nullable"
- After generation: run `build_runner` if using Freezed

---

**For complete guide**: Open `SETUP_GUIDE.md`
