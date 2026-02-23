# 📚 Documentation Index

> **Flutter Clean Architecture Generator v3.0**

All documentation lives in this folder. Start below based on what you need.

---

## 🚀 Getting Started

| File                                       | Purpose                                       | Read time |
| ------------------------------------------ | --------------------------------------------- | --------- |
| [QUICK_START_CARD.md](QUICK_START_CARD.md) | ⭐ **Start here** — 5-step visual walkthrough | 2 min     |
| [SETUP_GUIDE.md](SETUP_GUIDE.md)           | Full install + first feature tutorial         | 15 min    |
| [README.md](README.md)                     | Feature overview & generated file structure   | 5 min     |

## 📖 Reference

| File                                     | Purpose                                         | Read time |
| ---------------------------------------- | ----------------------------------------------- | --------- |
| [QUICK_REFERENCE.md](QUICK_REFERENCE.md) | One-page cheatsheet — commands, patterns, FAQ   | 3 min     |
| [COMPLETE_GUIDE.md](COMPLETE_GUIDE.md)   | Comprehensive deep-dive, all features & options | 35 min    |
| [ARCHITECTURE.md](ARCHITECTURE.md)       | Internal flow diagrams, component relationships | 10 min    |
| [CHANGELOG.md](CHANGELOG.md)             | Version history & roadmap                       | 5 min     |

## 📁 Examples

| File                                                                   | What it demonstrates            |
| ---------------------------------------------------------------------- | ------------------------------- |
| [examples/README.md](examples/README.md)                               | Overview of all example configs |
| [examples/user_profile_config.json](examples/user_profile_config.json) | User auth — 10 fields           |
| [examples/product_config.json](examples/product_config.json)           | E-commerce product — 12 fields  |
| [examples/blog_post_config.json](examples/blog_post_config.json)       | Blog / CMS — 15 fields          |

---

## 🗂️ What's New in v3.0

- **Multi-class schema parsing** — paste a `Welcome + Member` JSON or Dart schema, both get their own entity + model files
- **JSON input support** — paste raw JSON directly into the parser; nested objects become sub-classes automatically
- **Sub-class management panel** — add / edit / remove sub-classes manually with a full field editor dialog
- **Fields shown as a table** — Type / Field Name / Nullable? columns with inline double-click editing
- **Wizard navigation** — Back / Next / Generate buttons; Generate only visible on the last tab
- **Unit test generation** — 5 test files per feature (entity, model, repository, usecase, fixture helper)
- **Preview tree** — click any `.dart` file to preview its generated code; includes core & test files
- **Scrollable left panel** — Entity tab left side wraps in a Canvas scroller; never cuts off
- **Structure text mousewheel** — Options tab structure text captures its own scroll events
