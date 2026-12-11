"""مولّد تلقائياً — مكتبة pathspec لـ APL.

مكتبة pathspec للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pathspec، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PATHSPEC_FUNCS = {
    "باثسبيك_باتيرن_باتيرن": "pathspec.pattern.Pattern",
    "باثسبيك_باتيرن_باتيرن_طابق": "pathspec.pattern.Pattern.match",
    "باثسبيك_باتيرن_باتيرن_طابق_ملف": "pathspec.pattern.Pattern.match_file",
    "باثسبيك_باتيرن_ريجيكس_باتيرن": "pathspec.pattern.RegexPattern",
    "باثسبيك_باتيرن_ريجيكس_باتيرن_باتيرن_إلى_ريجيكس": "pathspec.pattern.RegexPattern.pattern_to_regex",
    "باثسبيك_باتيرن_ريجيكس_باتيرن_طابق_ملف": "pathspec.pattern.RegexPattern.match_file",
    "باثسبيك_باتيرن_ريجيكس_طابق_نتيجة": "pathspec.pattern.RegexMatchResult",
    "باثسبيك_باتيرنس_جيتويلدماتش_جيت_ويلد_طابق_باتيرن": "pathspec.patterns.gitwildmatch.GitWildMatchPattern",
    "باثسبيك_باتيرنس_جيتويلدماتش_جيت_ويلد_طابق_باتيرن_باتيرن_إلى_ريجيكس": "pathspec.patterns.gitwildmatch.GitWildMatchPattern.pattern_to_regex",
    "باثسبيك_باتيرنس_جيتيجنور_أساس_جيت_يجنور_باتيرن_خطأ": "pathspec.patterns.gitignore.base.GitIgnorePatternError",
    "باثسبيك_باتيرنس_جيتيجنور_باسيك_جيت_يجنور_باسيك_باتيرن": "pathspec.patterns.gitignore.basic.GitIgnoreBasicPattern",
    "باثسبيك_باتيرنس_جيتيجنور_باسيك_جيت_يجنور_باسيك_باتيرن_باتيرن_إلى_ريجيكس": "pathspec.patterns.gitignore.basic.GitIgnoreBasicPattern.pattern_to_regex",
    "باثسبيك_باتيرنس_جيتيجنور_سبيك_جيت_يجنور_سبيك_باتيرن": "pathspec.patterns.gitignore.spec.GitIgnoreSpecPattern",
    "باثسبيك_باتيرنس_جيتيجنور_سبيك_جيت_يجنور_سبيك_باتيرن_باتيرن_إلى_ريجيكس": "pathspec.patterns.gitignore.spec.GitIgnoreSpecPattern.pattern_to_regex",
    "باثسبيك_باثسبيك_مسار_سبيك": "pathspec.pathspec.PathSpec",
    "باثسبيك_باثسبيك_مسار_سبيك_تشيك_تري_فيليس": "pathspec.pathspec.PathSpec.check_tree_files",
    "باثسبيك_باثسبيك_مسار_سبيك_تشيك_فيليس": "pathspec.pathspec.PathSpec.check_files",
    "باثسبيك_باثسبيك_مسار_سبيك_تشيك_ملف": "pathspec.pathspec.PathSpec.check_file",
    "باثسبيك_باثسبيك_مسار_سبيك_طابق_تري": "pathspec.pathspec.PathSpec.match_tree",
    "باثسبيك_باثسبيك_مسار_سبيك_طابق_تري_فيليس": "pathspec.pathspec.PathSpec.match_tree_files",
    "باثسبيك_باثسبيك_مسار_سبيك_طابق_تري_ينتريس": "pathspec.pathspec.PathSpec.match_tree_entries",
    "باثسبيك_باثسبيك_مسار_سبيك_طابق_فيليس": "pathspec.pathspec.PathSpec.match_files",
    "باثسبيك_باثسبيك_مسار_سبيك_طابق_ملف": "pathspec.pathspec.PathSpec.match_file",
    "باثسبيك_باثسبيك_مسار_سبيك_طابق_ينتريس": "pathspec.pathspec.PathSpec.match_entries",
    "باثسبيك_باثسبيك_مسار_سبيك_فروم_أسطر": "pathspec.pathspec.PathSpec.from_lines",
    "باثسبيك_جيتيجنور_جيت_يجنور_سبيك": "pathspec.gitignore.GitIgnoreSpec",
    "باثسبيك_جيتيجنور_جيت_يجنور_سبيك_فروم_أسطر": "pathspec.gitignore.GitIgnoreSpec.from_lines",
    "باثسبيك_وتيل_ألحق_دير_سيب": "pathspec.util.append_dir_sep",
    "باثسبيك_وتيل_الريدي_ريجيستيريد_خطأ": "pathspec.util.AlreadyRegisteredError",
    "باثسبيك_وتيل_تري_ينتري": "pathspec.util.TreeEntry",
    "باثسبيك_وتيل_تري_ينتري_حالة": "pathspec.util.TreeEntry.stat",
    "باثسبيك_وتيل_تري_ينتري_هل_دير": "pathspec.util.TreeEntry.is_dir",
    "باثسبيك_وتيل_تري_ينتري_هل_سيملينك": "pathspec.util.TreeEntry.is_symlink",
    "باثسبيك_وتيل_تري_ينتري_هل_ملف": "pathspec.util.TreeEntry.is_file",
    "باثسبيك_وتيل_تشيك_طابق_ملف": "pathspec.util.check_match_file",
    "باثسبيك_وتيل_تشيك_نتيجة": "pathspec.util.CheckResult",
    "باثسبيك_وتيل_تكرار_تري": "pathspec.util.iter_tree",
    "باثسبيك_وتيل_تكرار_تري_فيليس": "pathspec.util.iter_tree_files",
    "باثسبيك_وتيل_تكرار_تري_ينتريس": "pathspec.util.iter_tree_entries",
    "باثسبيك_وتيل_ديتيليد_طابق_فيليس": "pathspec.util.detailed_match_files",
    "باثسبيك_وتيل_ريجيستير_باتيرن": "pathspec.util.register_pattern",
    "باثسبيك_وتيل_ريكورسيون_خطأ": "pathspec.util.RecursionError",
    "باثسبيك_وتيل_طابق_ديتيل": "pathspec.util.MatchDetail",
    "باثسبيك_وتيل_طابق_فيليس": "pathspec.util.match_files",
    "باثسبيك_وتيل_طابق_ملف": "pathspec.util.match_file",
    "باثسبيك_وتيل_لوكوب_باتيرن": "pathspec.util.lookup_pattern",
    "باثسبيك_وتيل_نورماليز_فيليس": "pathspec.util.normalize_files",
    "باثسبيك_وتيل_نورماليز_ملف": "pathspec.util.normalize_file",
}

PATHSPEC_CONSTS = {
}

IMPORT_MODULES = ['pathspec', 'pathspec.gitignore', 'pathspec.pathspec', 'pathspec.pattern', 'pathspec.patterns.gitignore.base', 'pathspec.patterns.gitignore.basic', 'pathspec.patterns.gitignore.spec', 'pathspec.patterns.gitwildmatch', 'pathspec.util']
IMPORT_CHECK = r"(?<![\w.])(?:pathspec)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PATHSPEC_HELP = [
    "# pathspec - مكتبة pathspec للغة APL",
]

_PATHSPEC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pathspec_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PATHSPEC_CONSTS:
        return PATHSPEC_CONSTS[word]
    if word in PATHSPEC_FUNCS:
        return PATHSPEC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PATHSPEC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PATHSPEC_TOKEN.sub(_pathspec_replace, text)
