# Example Configurations

This folder contains example configuration files that you can load into the generator to quickly set up common features.

## Available Examples

### 1. User Profile (`user_profile_config.json`)

A typical user profile feature with:

- Basic information (id, email, name)
- Optional bio and avatar
- Account metadata (creation date, verification status)
- Social features (follower count, interests)

**Use Case**: User management, social apps, authentication systems

### 2. Product (`product_config.json`)

E-commerce product feature with:

- Product details (name, description, category)
- Pricing (regular price, discount)
- Inventory (stock count, availability)
- Media (multiple images)
- Metadata (views, creation date)

**Use Case**: E-commerce apps, marketplace platforms, catalog systems

### 3. Blog Post (`blog_post_config.json`)

Content management feature with:

- Post content (title, body, excerpt)
- Author information
- Categorization (tags)
- Media (cover image)
- Engagement metrics (views, likes, comments)
- Publishing workflow (published status, featured flag)

**Use Case**: Blog platforms, content management, news apps

## How to Use

1. Open the generator
2. Click "📁 Load Config" button
3. Navigate to the `examples` folder
4. Select one of the JSON files
5. Click "Open"
6. Review and modify as needed
7. Click "✨ Generate Files"

## Creating Your Own

You can create your own configuration files by:

1. Setting up your feature in the generator
2. Clicking "💾 Save Config"
3. Saving to your preferred location
4. Reusing later by loading the file

## Configuration Format

```json
{
  "feature_name": "feature_name_in_snake_case",
  "base_path": "/absolute/path/to/your/flutter/project",
  "use_freezed": true,
  "use_dartz": true,
  "use_riverpod": true,
  "use_retrofit": false,
  "use_hive": true,
  "generate_tests": false,
  "fields": [
    ["FieldType", "fieldName", isNullable],
    ["String", "name", false],
    ["String", "bio", true],
    ["int", "age", false],
    ["DateTime", "createdAt", false]
  ]
}
```

## Field Types

- **Basic**: `String`, `int`, `double`, `bool`
- **Date/Time**: `DateTime`
- **Collections**: `List<String>`, `List<int>`, etc.
- **Custom**: Any custom type name

## Tips

- Always use snake_case for feature names
- Use camelCase for field names
- Set nullable to `true` for optional fields
- Update the `base_path` to your project location
- Enable packages based on your project needs

## More Examples Coming Soon

We'll add more examples for:

- Shopping cart
- Order management
- Chat messages
- Notifications
- Settings/preferences
- And more...

---

Feel free to share your own configurations!
