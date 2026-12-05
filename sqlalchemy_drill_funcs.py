"""مولّد تلقائياً — مكتبة sqlalchemy_drill لـ APL.

مكتبة sqlalchemy_drill للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_drill، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_DRILL_FUNCS = {
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت": "sqlalchemy_drill.base.DrillDialect",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_إنشاء_كونيكت_ارجس": "sqlalchemy_drill.base.DrillDialect.create_connect_args",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_جلب_بك_كونسترينت": "sqlalchemy_drill.base.DrillDialect.get_pk_constraint",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_جلب_بلوجين_نوع": "sqlalchemy_drill.base.DrillDialect.get_plugin_type",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_جلب_بيانات_نوع": "sqlalchemy_drill.base.DrillDialect.get_data_type",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_جلب_تابل_ناميس": "sqlalchemy_drill.base.DrillDialect.get_table_names",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_جلب_ستشيما_ناميس": "sqlalchemy_drill.base.DrillDialect.get_schema_names",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_جلب_سيليكتيد_ستوراج_بلوجين": "sqlalchemy_drill.base.DrillDialect.get_selected_storage_plugin",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_جلب_سيليكتيد_وركسباك": "sqlalchemy_drill.base.DrillDialect.get_selected_workspace",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_جلب_عرض_ناميس": "sqlalchemy_drill.base.DrillDialect.get_view_names",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_جلب_فوريجن_مفاتيح": "sqlalchemy_drill.base.DrillDialect.get_foreign_keys",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_جلب_كولومنس": "sqlalchemy_drill.base.DrillDialect.get_columns",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_جلب_ينديكسيس": "sqlalchemy_drill.base.DrillDialect.get_indexes",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_دبابي": "sqlalchemy_drill.base.DrillDialect.dbapi",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_دو_رولباك": "sqlalchemy_drill.base.DrillDialect.do_rollback",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_وبجيكت_اس_قاموس": "sqlalchemy_drill.base.DrillDialect.object_as_dict",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_يمبورت_دبابي": "sqlalchemy_drill.base.DrillDialect.import_dbapi",
    "سقلالتشيمي_دريل_أساس_دريل_دياليكت_يملك_تابل": "sqlalchemy_drill.base.DrillDialect.has_table",
    "سقلالتشيمي_دريل_أساس_دريل_كومبيلير_سادريل": "sqlalchemy_drill.base.DrillCompiler_sadrill",
    "سقلالتشيمي_دريل_أساس_دريل_كومبيلير_سادريل_افتراضي_فروم": "sqlalchemy_drill.base.DrillCompiler_sadrill.default_from",
    "سقلالتشيمي_دريل_أساس_دريل_كومبيلير_سادريل_فيسيت_تابل": "sqlalchemy_drill.base.DrillCompiler_sadrill.visit_table",
    "سقلالتشيمي_دريل_أساس_دريل_كومبيلير_سادريل_فيسيت_تابليسامبل": "sqlalchemy_drill.base.DrillCompiler_sadrill.visit_tablesample",
    "سقلالتشيمي_دريل_أساس_دريل_كومبيلير_سادريل_فيسيت_حرف_طول_فونك": "sqlalchemy_drill.base.DrillCompiler_sadrill.visit_char_length_func",
    "سقلالتشيمي_دريل_أساس_دريل_نوع_كومبيلير_سادريل": "sqlalchemy_drill.base.DrillTypeCompiler_sadrill",
    "سقلالتشيمي_دريل_أساس_دريل_نوع_كومبيلير_سادريل_فيسيت_JSON": "sqlalchemy_drill.base.DrillTypeCompiler_sadrill.visit_JSON",
    "سقلالتشيمي_دريل_أساس_دريل_يدينتيفير_بريبارير": "sqlalchemy_drill.base.DrillIdentifierPreparer",
    "سقلالتشيمي_دريل_أساس_دريل_يدينتيفير_بريبارير_فورمات_دريل_تابل": "sqlalchemy_drill.base.DrillIdentifierPreparer.format_drill_table",
    "سقلالتشيمي_دريل_جدبك_JDBC_خطأ": "sqlalchemy_drill.jdbc.JDBCError",
    "سقلالتشيمي_دريل_جدبك_دريل_دياليكت_جدبك": "sqlalchemy_drill.jdbc.DrillDialect_jdbc",
    "سقلالتشيمي_دريل_جدبك_دريل_دياليكت_جدبك_إنشاء_كونيكت_ارجس": "sqlalchemy_drill.jdbc.DrillDialect_jdbc.create_connect_args",
    "سقلالتشيمي_دريل_جدبك_دريل_دياليكت_جدبك_دبابي": "sqlalchemy_drill.jdbc.DrillDialect_jdbc.dbapi",
    "سقلالتشيمي_دريل_دريلدبابي_ابي_يكسيبتيونس_اوث_خطأ": "sqlalchemy_drill.drilldbapi.api_exceptions.AuthError",
    "سقلالتشيمي_دريل_دريلدبابي_ابي_يكسيبتيونس_بروجرامينج_خطأ": "sqlalchemy_drill.drilldbapi.api_exceptions.ProgrammingError",
    "سقلالتشيمي_دريل_دريلدبابي_ابي_يكسيبتيونس_خطأ": "sqlalchemy_drill.drilldbapi.api_exceptions.Error",
    "سقلالتشيمي_دريل_دريلدبابي_ابي_يكسيبتيونس_داتاباس_خطأ": "sqlalchemy_drill.drilldbapi.api_exceptions.DatabaseError",
    "سقلالتشيمي_دريل_دريلدبابي_ابي_يكسيبتيونس_دريل_وارنينج": "sqlalchemy_drill.drilldbapi.api_exceptions.DrillWarning",
    "سقلالتشيمي_دريل_دريلدبابي_ابي_يكسيبتيونس_كورسور_كلوسيد_استثناء": "sqlalchemy_drill.drilldbapi.api_exceptions.CursorClosedException",
    "سقلالتشيمي_دريل_دريلدبابي_ابي_يكسيبتيونس_كونيكتيون_كلوسيد_استثناء": "sqlalchemy_drill.drilldbapi.api_exceptions.ConnectionClosedException",
    "سقلالتشيمي_دريل_دريلدبابي_ابي_يكسيبتيونس_نوت_سوبورتيد_خطأ": "sqlalchemy_drill.drilldbapi.api_exceptions.NotSupportedError",
    "سقلالتشيمي_دريل_دريلدبابي_ابي_يكسيبتيونس_وبيراتيونال_خطأ": "sqlalchemy_drill.drilldbapi.api_exceptions.OperationalError",
    "سقلالتشيمي_دريل_دريلدبابي_ابي_يكسيبتيونس_ينتيجريتي_خطأ": "sqlalchemy_drill.drilldbapi.api_exceptions.IntegrityError",
    "سقلالتشيمي_دريل_دريلدبابي_ابي_يكسيبتيونس_ينتيرفاك_خطأ": "sqlalchemy_drill.drilldbapi.api_exceptions.InterfaceError",
    "سقلالتشيمي_دريل_دريلدبابي_ابي_يكسيبتيونس_ينتيرنال_خطأ": "sqlalchemy_drill.drilldbapi.api_exceptions.InternalError",
    "سقلالتشيمي_دريل_سادريل_دريل_دياليكت_سادريل": "sqlalchemy_drill.sadrill.DrillDialect_sadrill",
    "سقلالتشيمي_دريل_سادريل_دريل_دياليكت_سادريل_إنشاء_كونيكت_ارجس": "sqlalchemy_drill.sadrill.DrillDialect_sadrill.create_connect_args",
    "سقلالتشيمي_دريل_سادريل_دريل_دياليكت_سادريل_دبابي": "sqlalchemy_drill.sadrill.DrillDialect_sadrill.dbapi",
    "سقلالتشيمي_دريل_سادريل_دريل_دياليكت_سادريل_يمبورت_دبابي": "sqlalchemy_drill.sadrill.DrillDialect_sadrill.import_dbapi",
}

SQLALCHEMY_DRILL_CONSTS = {
}

IMPORT_MODULES = ['sqlalchemy_drill', 'sqlalchemy_drill.base', 'sqlalchemy_drill.drilldbapi.api_exceptions', 'sqlalchemy_drill.jdbc', 'sqlalchemy_drill.sadrill']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_drill)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_DRILL_HELP = [
    "# sqlalchemy_drill - مكتبة sqlalchemy_drill للغة APL",
]

_SQLALCHEMY_DRILL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_drill_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_DRILL_CONSTS:
        return SQLALCHEMY_DRILL_CONSTS[word]
    if word in SQLALCHEMY_DRILL_FUNCS:
        return SQLALCHEMY_DRILL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_DRILL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_DRILL_TOKEN.sub(_sqlalchemy_drill_replace, text)
