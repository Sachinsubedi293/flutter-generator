# 📖 Setup Guide

> Complete installation and first-feature walkthrough for Flutter Clean Architecture Generator v3.0

---

## Prerequisites

| Requirement | Minimum version | Check                        |
| ----------- | --------------- | ---------------------------- |
| Python      | 3.8             | `python --version`           |
| tkinter     | bundled         | `python -c "import tkinter"` |
| Flutter     | any             | `flutter --version`          |

---

## Installation

### 1 — Clone or download the generator

```bash
git clone <repo-url>
cd flutter-clean-arch-generator
```

Or simply unzip the archive into any folder.

### 2 — Install Python dependencies

```bash
pip install -r requirements.txt
```

The only external dependency is `pyyaml`. `tkinter` comes bundled with standard Python on all platforms.

### 3 — Launch

**Windows:**

```
double-click run_generator.bat
```

or

```
python flutter_clean_arch_generator.py
```

**macOS / Linux:**

```bash
chmod +x run_generator.sh
./run_generator.sh
```

---

## Walkthrough — Your First Feature

### Scenario: `user_profile` feature with nested `Address` object

---

### Step 1 — Basic Setup

1. Open the generator. You land on the **Basic Setup** tab.
2. Click **Browse** next to _Flutter Project Path_ and navigate to your project root (where `pubspec.yaml` lives), or click **Auto-detect**.
3. In _Feature Name_ type: `user_profile`
4. Click **Next ▶**

---

### Step 2 — Entity & Fields

You have three ways to add fields:

#### A. Paste JSON

Paste the following into the right panel and click **🔍 Parse Fields**:

```json
{
  "id": "abc123",
  "name": "Alice",
  "age": 30,
  "isActive": true,
  "createdAt": "2024-01-01T00:00:00Z",
  "address": {
    "street": "123 Main St",
    "city": "Springfield",
    "zip": "12345"
  }
}
```

The generator will:

- Add 6 primary fields to the field table
- Detect `address` as a nested object → create `Address` sub-class with 3 fields

#### B. Paste Dart code

Paste your existing entity class. Multi-class schemas are supported:

```dart
class UserProfile {
  final String id;
  final String name;
  final int age;
  final bool isActive;
  final DateTime createdAt;
  final Address address;
  UserProfile({...});
}

class Address {
  final String street;
  final String city;
  final String zip;
  Address({...});
}
```

Both classes are detected. `UserProfile` becomes the primary entity; `Address` goes into the sub-classes panel.

#### C. Manual entry

1. Select `String` from the **Type** dropdown, type `id` in **Name**, click **➕ Add Field**
2. Repeat for each field
3. To add the `Address` sub-class: click **➕ Add Sub-Class**, enter `Address` as the class name, add fields `street`, `city`, `zip`, check _Also add this class as a field_, click **Save**

---

### Step 3 — Options

1. Check **✨ Use Freezed** for immutable classes
2. Check **🎯 Use Dartz** for `Either<Failure, T>` types
3. Check **🔄 Use Riverpod** for state management
4. Check **🧪 Generate Unit Tests** ← new in v3
5. Leave Retrofit / Hive unchecked for now
6. The **File Structure Preview** will show you every file that will be created
7. Click **Next ▶**

---

### Step 4 — Preview & Generate

1. The **Preview** tab shows a file tree on the left. Click any node to see its generated Dart code:
   - `user_profile.dart` — your Freezed entity
   - `user_profile_model.dart` — model with `fromJson` / `toJson`
   - `address.dart` — the sub-class entity
   - `address_model.dart` — the sub-class model
   - `user_profile_entity_test.dart` — entity test stub
   - etc.
2. When satisfied, click **✨ Generate Files**

---

### Step 5 — Flutter

```bash
flutter pub get
flutter pub run build_runner build --delete-conflicting-outputs
```

---

## Generated Code Preview

### `user_profile.dart` (Freezed entity)

```dart
import 'package:freezed_annotation/freezed_annotation.dart';
import 'address.dart';

part 'user_profile.freezed.dart';

@freezed
class UserProfile with _$UserProfile {
  const factory UserProfile({
    required String id,
    required String name,
    required int age,
    required bool isActive,
    required DateTime createdAt,
    required Address address,
  }) = _UserProfile;
}
```

### `user_profile_model.dart`

```dart
import 'user_profile.dart';
import 'address_model.dart';

class UserProfileModel extends UserProfile {
  const UserProfileModel({ ... });

  factory UserProfileModel.fromJson(Map<String, dynamic> json) =>
    UserProfileModel(
      id:        json['id'] as String,
      name:      json['name'] as String,
      age:       json['age'] as int,
      isActive:  json['isActive'] as bool,
      createdAt: DateTime.parse(json['createdAt'] as String),
      address:   AddressModel.fromJson(json['address'] as Map<String, dynamic>),
    );

  Map<String, dynamic> toJson() => {
    'id':        id,
    'name':      name,
    'age':       age,
    'isActive':  isActive,
    'createdAt': createdAt.toIso8601String(),
    'address':   (address as AddressModel).toJson(),
  };
  ...
}
```

### `user_profile_entity_test.dart`

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:your_app/features/user_profile/domain/entities/user_profile.dart';

void main() {
  group('UserProfile entity', () {
    late UserProfile entity;
    setUp(() {
      entity = UserProfile(
        id: 'test_value',
        name: 'test_value',
        age: 0,
        isActive: false,
        createdAt: DateTime(2024, 1, 1),
        address: Address(),
      );
    });

    test('should create a valid UserProfile', () {
      expect(entity.id, 'test_value');
      ...
    });

    test('copyWith should return entity with updated id', () {
      final updated = entity.copyWith(id: 'test_value');
      expect(updated.id, 'test_value');
    });
  });
}
```

> Replace `your_app` with your actual package name from `pubspec.yaml`.

---

## Troubleshooting

### `ModuleNotFoundError: No module named 'yaml'`

```bash
pip install pyyaml
```

### `build_runner` fails with conflicting outputs

```bash
flutter pub run build_runner build --delete-conflicting-outputs
```

### `No module named 'tkinter'`

On Ubuntu / Debian:

```bash
sudo apt-get install python3-tk
```

### Parser detected wrong primary class

The parser picks the class that is **not referenced** by other classes. If it's wrong, manually set the feature name and delete unwanted fields from the table.

### Sub-class not appearing as a field type option

After adding a sub-class via ➕, the Add Field type combo refreshes automatically. If not, click elsewhere and re-open the combo.
