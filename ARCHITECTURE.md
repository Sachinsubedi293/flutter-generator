# 🎨 Generator Workflow & Architecture

## Visual Workflow

```
┌─────────────────────────────────────────────────────────────────────┐
│                    FLUTTER CLEAN ARCH GENERATOR                     │
│                           Main Window                                │
└─────────────────────────────────────────────────────────────────────┘
                                  │
                    ┌─────────────┴─────────────┐
                    ▼                           ▼
        ┌───────────────────┐       ┌──────────────────┐
        │   USER  INPUT     │       │   TEMPLATES      │
        │                   │       │                  │
        │ • Project Path    │       │ • Auth Template  │
        │ • Feature Name    │       │ • Product Temp   │
        │ • Entity Fields   │       │ • Blog Template  │
        │ • Package Options │       │ • Order Template │
        └────────┬──────────┘       └────────┬─────────┘
                 │                           │
                 └────────────┬──────────────┘
                              ▼
                  ┌───────────────────────┐
                  │   FIELD PROCESSOR     │
                  │                       │
                  │ • Parse Code          │
                  │ • Extract Fields      │
                  │ • Validate Types      │
                  │ • Handle Nullability  │
                  └──────────┬────────────┘
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
    ┌─────────────┐  ┌─────────────┐  ┌─────────────┐
    │   ENTITY    │  │    MODEL    │  │  REPOSITORY │
    │  GENERATOR  │  │  GENERATOR  │  │  GENERATOR  │
    └──────┬──────┘  └──────┬──────┘  └──────┬──────┘
           │                │                │
           └────────────────┼────────────────┘
                            ▼
              ┌─────────────────────────┐
              │      USECASE            │
              │      GENERATOR          │
              └────────────┬────────────┘
                           │
              ┌────────────┼────────────┐
              ▼            ▼            ▼
    ┌─────────────┐  ┌──────────┐  ┌──────────────┐
    │ DATASOURCE  │  │ PROVIDER │  │ FILE WRITER  │
    │  GENERATOR  │  │GENERATOR │  │              │
    └─────────────┘  └──────────┘  └──────┬───────┘
                                           │
                                           ▼
                              ┌────────────────────────┐
                              │   GENERATED FILES      │
                              │                        │
                              │ • {feature}.dart       │
                              │ • {feature}_model.dart │
                              │ • {feature}_repo.dart  │
                              │ • {feature}_usecase.dart│
                              │ • {feature}_providers.dart│
                              │ • datasources          │
                              └────────────────────────┘
```

## Component Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                    GENERATOR COMPONENTS                       │
└──────────────────────────────────────────────────────────────┘

┌─────────────────────┐
│   Main Application  │
│                     │
│ • Window Setup      │
│ • Tab Management    │
│ • Event Handling    │
│ • UI Layout         │
└──────────┬──────────┘
           │
           ├────────────────────┬────────────────────┐
           ▼                    ▼                    ▼
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│   UI LAYER       │  │  UTILS LAYER     │  │ GENERATORS LAYER │
│                  │  │                  │  │                  │
│ • ModernTheme    │  │ • FileUtils      │  │ • EntityGen      │
│ • Tabs           │  │ • ConfigManager  │  │ • ModelGen       │
│ • Forms          │  │ • CodeParser     │  │ • RepositoryGen  │
│ • Previews       │  │ • StructureGen   │  │ • UseCaseGen     │
│                  │  │                  │  │ • ProviderGen    │
│                  │  │                  │  │ • DataSourceGen  │
└──────────────────┘  └──────────────────┘  └──────────────────┘
```

## Data Flow

```
USER INPUT
    │
    ├─► Feature Name (snake_case)
    │       │
    │       └─► Convert to PascalCase for classes
    │
    ├─► Entity Fields
    │       │
    │       ├─► Type validation
    │       ├─► Nullable check
    │       └─► Field list storage
    │
    ├─► Package Options
    │       │
    │       ├─► Freezed → Add freezed annotations
    │       ├─► Dartz → Use Either types
    │       ├─► Riverpod → Generate providers
    │       ├─► Retrofit → Use annotations
    │       └─► Hive → Use Hive boxes
    │
    └─► Project Path
            │
            └─► Validate and create structure

GENERATION PROCESS
    │
    ├─► Create folder structure
    │       └─► data/datasources/models/repositories
    │       └─► domain/entities/repositories/usecases
    │       └─► presentation/screens/widgets
    │       └─► providers/
    │
    ├─► Generate entity file
    │       └─► Apply freezed if enabled
    │       └─► Add fields with types
    │
    ├─► Generate model file
    │       └─► Add JSON serialization
    │       └─► Add fromEntity/toEntity methods
    │       └─► Apply freezed if enabled
    │
    ├─► Generate repository interface
    │       └─► Define CRUD methods
    │       └─► Use Either if Dartz enabled
    │
    ├─► Generate repository implementation
    │       └─► Coordinate datasources
    │       └─► Handle errors
    │       └─► Map models to entities
    │
    ├─► Generate use case
    │       └─► Single responsibility
    │       └─► Call repository methods
    │
    ├─► Generate data sources
    │       ├─► Remote: API calls with Dio/Retrofit
    │       └─► Local: Cache with Hive/SharedPrefs
    │
    └─► Generate providers
            └─► Dependency injection chain
            └─► State notifiers
            └─► Provider hierarchy

OUTPUT
    │
    └─► Complete feature structure ready to use
```

## Tab Structure

```
┌───────────────────────────────────────────────────────────────┐
│  📁 Basic Setup  │  🏗️ Entity & Fields  │  ⚙️ Options  │  👁️ Preview  │
└───────────────────────────────────────────────────────────────┘
│
├─► Basic Setup Tab
│   ├─ Project Location Section
│   │  ├─ Path Input Field
│   │  ├─ Browse Button
│   │  └─ Auto-Detect Button
│   │
│   ├─ Feature Information Section
│   │  └─ Feature Name Input
│   │
│   └─ Quick Templates Section
│      ├─ Auth Template Button
│      ├─ Product Template Button
│      ├─ Blog Template Button
│      └─ Order Template Button
│
├─► Entity & Fields Tab
│   ├─ Field List (Left Panel)
│   │  ├─ Listbox with fields
│   │  └─ Add/Remove buttons
│   │
│   ├─ Add Field Form
│   │  ├─ Type Combobox
│   │  ├─ Name Input
│   │  ├─ Nullable Checkbox
│   │  └─ Add Button
│   │
│   └─ Code Parser (Right Panel)
│      ├─ Code Text Area
│      ├─ Parse Button
│      └─ Load Example Button
│
├─► Options Tab
│   ├─ Package Dependencies
│   │  ├─ Freezed Checkbox
│   │  ├─ Dartz Checkbox
│   │  ├─ Riverpod Checkbox
│   │  ├─ Retrofit Checkbox
│   │  └─ Hive Checkbox
│   │
│   ├─ Generation Options
│   │  └─ Generate Tests Checkbox
│   │
│   └─ File Structure Preview
│      └─ Preview Text Area
│
└─► Preview Tab
    ├─ File Selector Combobox
    ├─ Preview Text Area
    └─ Refresh Button
```

## State Management

```
APPLICATION STATE
│
├─► UI State
│   ├─ Current Tab
│   ├─ Input Values
│   ├─ Selection States
│   └─ Preview Content
│
├─► Configuration State
│   ├─ Base Path
│   ├─ Feature Name
│   ├─ Entity Fields List
│   └─ Package Options
│
└─► Generation State
    ├─ Validation Status
    ├─ Generation Progress
    └─ Error Messages

STATE FLOW
│
User Input → Validation → Storage → Generation → Output
    │           │            │           │          │
    │           │            │           │          └─► Files Created
    │           │            │           └─► Code Generated
    │           │            └─► State Updated
    │           └─► Errors Shown
    └─► Events Triggered
```

## File Generation Flow

```
ENTITY GENERATION
│
├─► Parse feature name
├─► Get field list
├─► Check Freezed option
│   ├─► Yes: Generate with @freezed
│   └─► No: Generate plain class
├─► Add imports
├─► Generate class structure
├─► Add fields
└─► Write to file

MODEL GENERATION
│
├─► Parse feature name
├─► Get field list
├─► Check Freezed option
├─► Add JSON annotations
├─► Generate fromJson/toJson
├─► Generate fromEntity/toEntity
└─► Write to file

REPOSITORY GENERATION
│
├─► Generate interface
│   ├─► Define CRUD methods
│   ├─► Use Either if Dartz
│   └─► Write interface file
│
└─► Generate implementation
    ├─► Add datasource dependencies
    ├─► Implement CRUD methods
    ├─► Add error handling
    ├─► Map models to entities
    └─► Write implementation file
```

## Error Handling

```
VALIDATION CHECKS
│
├─► Project Path
│   ├─► Path exists?
│   ├─► Has lib/ folder?
│   └─► Has pubspec.yaml?
│
├─► Feature Name
│   ├─► Not empty?
│   ├─► Valid snake_case?
│   └─► No special chars?
│
├─► Entity Fields
│   ├─► At least one field?
│   ├─► Valid types?
│   └─► Valid names?
│
└─► Generation Process
    ├─► Write permissions?
    ├─► Folder creation success?
    └─► File write success?

ERROR MESSAGES
│
├─► User-friendly dialogs
├─► Specific error descriptions
└─► Suggested solutions
```

## Package Integration

```
FREEZED INTEGRATION
│
├─► Add @freezed annotation
├─► Generate part files
├─► Add factory constructors
├─► Enable copyWith method
└─► Enable equality

DARTZ INTEGRATION
│
├─► Import dartz package
├─► Use Either<L, R> for returns
├─► Use Option<T> for nullables
└─► Add fold methods

RIVERPOD INTEGRATION
│
├─► Create provider hierarchy
│   ├─► DataSource Providers
│   ├─► Repository Provider
│   ├─► UseCase Provider
│   └─► State Providers
│
├─► Generate state notifiers
└─► Add dependency injection

RETROFIT INTEGRATION
│
├─► Add @RestApi annotation
├─► Add HTTP method annotations
├─► Generate .g.dart file
└─► Configure Dio instance

HIVE INTEGRATION
│
├─► Generate type adapter
├─► Add @HiveType annotation
├─► Configure boxes
└─► Handle CRUD operations
```

---

This visual guide helps understand the internal architecture and workflow of the generator tool.
