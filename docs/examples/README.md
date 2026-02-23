# Example Configurations

Ready-to-use config files for the Flutter Clean Architecture Generator v3.0.

## Usage

Load any file via the app's **Load Config** button, or pass it as a CLI argument:

```bash
python flutter_clean_arch_generator.py examples/user_profile_config.json
```

Remember to update `base_path` to your actual Flutter project directory.

---

## Available Examples

| File                                                 | Feature                                  | Packages                                     | Tests |
| ---------------------------------------------------- | ---------------------------------------- | -------------------------------------------- | ----- |
| [user_profile_config.json](user_profile_config.json) | User profile with bio, avatar, interests | Freezed + Dartz + Riverpod + Hive            | ❌    |
| [product_config.json](product_config.json)           | E-commerce product with pricing, stock   | Freezed + Dartz + Riverpod + Retrofit + Hive | ❌    |
| [blog_post_config.json](blog_post_config.json)       | Blog post with tags, author fields       | Freezed + Dartz + Riverpod + Hive            | ✅    |

---

## Creating Your Own Config

1. Configure a feature in the app
2. Click **Save Config** at the bottom
3. Share or reuse it across projects

Config schema:

```json
{
  "feature_name": "snake_case_name",
  "base_path": "/path/to/flutter/project",
  "use_freezed": true,
  "use_dartz": true,
  "use_riverpod": true,
  "use_retrofit": false,
  "use_hive": false,
  "generate_tests": true,
  "fields": [
    ["String", "id", false],
    ["String?", "nickname", true]
  ],
  "sub_classes": {
    "Address": [
      ["String", "street", false],
      ["String", "city", false]
    ]
  }
}
```

Field tuple: `[type, name, isNullable]`  
Sub-class map: `{ "ClassName": [[type, name, nullable], …] }`
