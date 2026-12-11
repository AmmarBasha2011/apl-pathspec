# مكتبة pathspec للغة APL

مكتبة pathspec للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pathspec`.

## التثبيت

```
عمار مكتبة تحميل pathspec
```

أو من داخل مشروعك:

```apl
استورد pathspec
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pathspec`، فلازم تكون متسطبة:

```
pip install pathspec
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 48، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باثسبيك_باتيرن_باتيرن` | `pathspec.pattern.Pattern` | دالة |
| `باثسبيك_باتيرن_باتيرن_طابق` | `pathspec.pattern.Pattern.match` | دالة |
| `باثسبيك_باتيرن_باتيرن_طابق_ملف` | `pathspec.pattern.Pattern.match_file` | دالة |
| `باثسبيك_باتيرن_ريجيكس_باتيرن` | `pathspec.pattern.RegexPattern` | دالة |
| `باثسبيك_باتيرن_ريجيكس_باتيرن_باتيرن_إلى_ريجيكس` | `pathspec.pattern.RegexPattern.pattern_to_regex` | دالة |
| `باثسبيك_باتيرن_ريجيكس_باتيرن_طابق_ملف` | `pathspec.pattern.RegexPattern.match_file` | دالة |
| `باثسبيك_باتيرن_ريجيكس_طابق_نتيجة` | `pathspec.pattern.RegexMatchResult` | دالة |
| `باثسبيك_باتيرنس_جيتويلدماتش_جيت_ويلد_طابق_باتيرن` | `pathspec.patterns.gitwildmatch.GitWildMatchPattern` | دالة |
| `باثسبيك_باتيرنس_جيتويلدماتش_جيت_ويلد_طابق_باتيرن_باتيرن_إلى_ريجيكس` | `pathspec.patterns.gitwildmatch.GitWildMatchPattern.pattern_to_regex` | دالة |
| `باثسبيك_باتيرنس_جيتيجنور_أساس_جيت_يجنور_باتيرن_خطأ` | `pathspec.patterns.gitignore.base.GitIgnorePatternError` | دالة |
| `باثسبيك_باتيرنس_جيتيجنور_باسيك_جيت_يجنور_باسيك_باتيرن` | `pathspec.patterns.gitignore.basic.GitIgnoreBasicPattern` | دالة |
| `باثسبيك_باتيرنس_جيتيجنور_باسيك_جيت_يجنور_باسيك_باتيرن_باتيرن_إلى_ريجيكس` | `pathspec.patterns.gitignore.basic.GitIgnoreBasicPattern.pattern_to_regex` | دالة |
| `باثسبيك_باتيرنس_جيتيجنور_سبيك_جيت_يجنور_سبيك_باتيرن` | `pathspec.patterns.gitignore.spec.GitIgnoreSpecPattern` | دالة |
| `باثسبيك_باتيرنس_جيتيجنور_سبيك_جيت_يجنور_سبيك_باتيرن_باتيرن_إلى_ريجيكس` | `pathspec.patterns.gitignore.spec.GitIgnoreSpecPattern.pattern_to_regex` | دالة |
| `باثسبيك_باثسبيك_مسار_سبيك` | `pathspec.pathspec.PathSpec` | دالة |
| `باثسبيك_باثسبيك_مسار_سبيك_تشيك_تري_فيليس` | `pathspec.pathspec.PathSpec.check_tree_files` | دالة |
| `باثسبيك_باثسبيك_مسار_سبيك_تشيك_فيليس` | `pathspec.pathspec.PathSpec.check_files` | دالة |
| `باثسبيك_باثسبيك_مسار_سبيك_تشيك_ملف` | `pathspec.pathspec.PathSpec.check_file` | دالة |
| `باثسبيك_باثسبيك_مسار_سبيك_طابق_تري` | `pathspec.pathspec.PathSpec.match_tree` | دالة |
| `باثسبيك_باثسبيك_مسار_سبيك_طابق_تري_فيليس` | `pathspec.pathspec.PathSpec.match_tree_files` | دالة |
| `باثسبيك_باثسبيك_مسار_سبيك_طابق_تري_ينتريس` | `pathspec.pathspec.PathSpec.match_tree_entries` | دالة |
| `باثسبيك_باثسبيك_مسار_سبيك_طابق_فيليس` | `pathspec.pathspec.PathSpec.match_files` | دالة |
| `باثسبيك_باثسبيك_مسار_سبيك_طابق_ملف` | `pathspec.pathspec.PathSpec.match_file` | دالة |
| `باثسبيك_باثسبيك_مسار_سبيك_طابق_ينتريس` | `pathspec.pathspec.PathSpec.match_entries` | دالة |
| `باثسبيك_باثسبيك_مسار_سبيك_فروم_أسطر` | `pathspec.pathspec.PathSpec.from_lines` | دالة |
| `باثسبيك_جيتيجنور_جيت_يجنور_سبيك` | `pathspec.gitignore.GitIgnoreSpec` | دالة |
| `باثسبيك_جيتيجنور_جيت_يجنور_سبيك_فروم_أسطر` | `pathspec.gitignore.GitIgnoreSpec.from_lines` | دالة |
| `باثسبيك_وتيل_ألحق_دير_سيب` | `pathspec.util.append_dir_sep` | دالة |
| `باثسبيك_وتيل_الريدي_ريجيستيريد_خطأ` | `pathspec.util.AlreadyRegisteredError` | دالة |
| `باثسبيك_وتيل_تري_ينتري` | `pathspec.util.TreeEntry` | دالة |
| `باثسبيك_وتيل_تري_ينتري_حالة` | `pathspec.util.TreeEntry.stat` | دالة |
| `باثسبيك_وتيل_تري_ينتري_هل_دير` | `pathspec.util.TreeEntry.is_dir` | دالة |
| `باثسبيك_وتيل_تري_ينتري_هل_سيملينك` | `pathspec.util.TreeEntry.is_symlink` | دالة |
| `باثسبيك_وتيل_تري_ينتري_هل_ملف` | `pathspec.util.TreeEntry.is_file` | دالة |
| `باثسبيك_وتيل_تشيك_طابق_ملف` | `pathspec.util.check_match_file` | دالة |
| `باثسبيك_وتيل_تشيك_نتيجة` | `pathspec.util.CheckResult` | دالة |
| `باثسبيك_وتيل_تكرار_تري` | `pathspec.util.iter_tree` | دالة |
| `باثسبيك_وتيل_تكرار_تري_فيليس` | `pathspec.util.iter_tree_files` | دالة |
| `باثسبيك_وتيل_تكرار_تري_ينتريس` | `pathspec.util.iter_tree_entries` | دالة |
| `باثسبيك_وتيل_ديتيليد_طابق_فيليس` | `pathspec.util.detailed_match_files` | دالة |
| `باثسبيك_وتيل_ريجيستير_باتيرن` | `pathspec.util.register_pattern` | دالة |
| `باثسبيك_وتيل_ريكورسيون_خطأ` | `pathspec.util.RecursionError` | دالة |
| `باثسبيك_وتيل_طابق_ديتيل` | `pathspec.util.MatchDetail` | دالة |
| `باثسبيك_وتيل_طابق_فيليس` | `pathspec.util.match_files` | دالة |
| `باثسبيك_وتيل_طابق_ملف` | `pathspec.util.match_file` | دالة |
| `باثسبيك_وتيل_لوكوب_باتيرن` | `pathspec.util.lookup_pattern` | دالة |
| `باثسبيك_وتيل_نورماليز_فيليس` | `pathspec.util.normalize_files` | دالة |
| `باثسبيك_وتيل_نورماليز_ملف` | `pathspec.util.normalize_file` | دالة |
