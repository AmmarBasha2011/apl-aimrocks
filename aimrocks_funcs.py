"""مولّد تلقائياً — مكتبة aimrocks لـ APL.

مكتبة aimrocks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aimrocks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIMROCKS_FUNCS = {
    "يمروكس_ليب_روكسدب_DB": "aimrocks.lib_rocksdb.DB",
    "يمروكس_ليب_روكسدب_DB_أسقط_كولومن_فاميلي": "aimrocks.lib_rocksdb.DB.drop_column_family",
    "يمروكس_ليب_روكسدب_DB_أغلق": "aimrocks.lib_rocksdb.DB.close",
    "يمروكس_ليب_روكسدب_DB_إنشاء_كولومن_فاميلي": "aimrocks.lib_rocksdb.DB.create_column_family",
    "يمروكس_ليب_روكسدب_DB_احذف": "aimrocks.lib_rocksdb.DB.delete",
    "يمروكس_ليب_روكسدب_DB_احذف_سينجل": "aimrocks.lib_rocksdb.DB.delete_single",
    "يمروكس_ليب_روكسدب_DB_احذف_مدى": "aimrocks.lib_rocksdb.DB.delete_range",
    "يمروكس_ليب_روكسدب_DB_اكتب": "aimrocks.lib_rocksdb.DB.write",
    "يمروكس_ليب_روكسدب_DB_بوت": "aimrocks.lib_rocksdb.DB.put",
    "يمروكس_ليب_روكسدب_DB_تري_كاتش_وب_ويث_بريماري": "aimrocks.lib_rocksdb.DB.try_catch_up_with_primary",
    "يمروكس_ليب_روكسدب_DB_جلب": "aimrocks.lib_rocksdb.DB.get",
    "يمروكس_ليب_روكسدب_DB_جلب_بروبيرتي": "aimrocks.lib_rocksdb.DB.get_property",
    "يمروكس_ليب_روكسدب_DB_جلب_كولومن_فاميلي": "aimrocks.lib_rocksdb.DB.get_column_family",
    "يمروكس_ليب_روكسدب_DB_جلب_ليف_فيليس_ميتاداتا": "aimrocks.lib_rocksdb.DB.get_live_files_metadata",
    "يمروكس_ليب_روكسدب_DB_سنابشوت": "aimrocks.lib_rocksdb.DB.snapshot",
    "يمروكس_ليب_روكسدب_DB_فلوش": "aimrocks.lib_rocksdb.DB.flush",
    "يمروكس_ليب_روكسدب_DB_فلوش_وال": "aimrocks.lib_rocksdb.DB.flush_wal",
    "يمروكس_ليب_روكسدب_DB_كومباكت_مدى": "aimrocks.lib_rocksdb.DB.compact_range",
    "يمروكس_ليب_روكسدب_DB_مفتاح_مي_يكسيست": "aimrocks.lib_rocksdb.DB.key_may_exist",
    "يمروكس_ليب_روكسدب_DB_مولتي_جلب": "aimrocks.lib_rocksdb.DB.multi_get",
    "يمروكس_ليب_روكسدب_DB_ميرج": "aimrocks.lib_rocksdb.DB.merge",
    "يمروكس_ليب_روكسدب_DB_يتيرسفالويس": "aimrocks.lib_rocksdb.DB.itersvalues",
    "يمروكس_ليب_روكسدب_DB_يتيرسكيس": "aimrocks.lib_rocksdb.DB.iterskeys",
    "يمروكس_ليب_روكسدب_DB_يتيرسيتيمس": "aimrocks.lib_rocksdb.DB.itersitems",
    "يمروكس_ليب_روكسدب_DB_يتيرفالويس": "aimrocks.lib_rocksdb.DB.itervalues",
    "يمروكس_ليب_روكسدب_DB_يتيركيس": "aimrocks.lib_rocksdb.DB.iterkeys",
    "يمروكس_ليب_روكسدب_DB_يتيريتيمس": "aimrocks.lib_rocksdb.DB.iteritems",
    "يمروكس_ليب_روكسدب_IDB": "aimrocks.lib_rocksdb.IDB",
    "يمروكس_ليب_روكسدب_IDB_احذف_سينجل": "aimrocks.lib_rocksdb.IDB.delete_single",
    "يمروكس_ليب_روكسدب_IDB_احذف_مدى": "aimrocks.lib_rocksdb.IDB.delete_range",
    "يمروكس_ليب_روكسدب_IDB_اكتب": "aimrocks.lib_rocksdb.IDB.write",
    "يمروكس_ليب_روكسدب_IDB_بوت": "aimrocks.lib_rocksdb.IDB.put",
    "يمروكس_ليب_روكسدب_IDB_جلب": "aimrocks.lib_rocksdb.IDB.get",
    "يمروكس_ليب_روكسدب_IDB_فلوش": "aimrocks.lib_rocksdb.IDB.flush",
    "يمروكس_ليب_روكسدب_IDB_فلوش_وال": "aimrocks.lib_rocksdb.IDB.flush_wal",
    "يمروكس_ليب_روكسدب_IDB_مفتاح_مي_يكسيست": "aimrocks.lib_rocksdb.IDB.key_may_exist",
    "يمروكس_ليب_روكسدب_IDB_مولتي_جلب": "aimrocks.lib_rocksdb.IDB.multi_get",
    "يمروكس_ليب_روكسدب_IDB_ميرج": "aimrocks.lib_rocksdb.IDB.merge",
    "يمروكس_ليب_روكسدب_IDB_يتيرفالويس": "aimrocks.lib_rocksdb.IDB.itervalues",
    "يمروكس_ليب_روكسدب_IDB_يتيركيس": "aimrocks.lib_rocksdb.IDB.iterkeys",
    "يمروكس_ليب_روكسدب_IDB_يتيريتيمس": "aimrocks.lib_rocksdb.IDB.iteritems",
    "يمروكس_ليب_روكسدب_أساس_مكرر": "aimrocks.lib_rocksdb.BaseIterator",
    "يمروكس_ليب_روكسدب_أساس_مكرر_ابحث": "aimrocks.lib_rocksdb.BaseIterator.seek",
    "يمروكس_ليب_روكسدب_أساس_مكرر_ابحث_إلى_آخر": "aimrocks.lib_rocksdb.BaseIterator.seek_to_last",
    "يمروكس_ليب_روكسدب_أساس_مكرر_ابحث_إلى_أول": "aimrocks.lib_rocksdb.BaseIterator.seek_to_first",
    "يمروكس_ليب_روكسدب_أساس_مكرر_ابحث_فور_بريف": "aimrocks.lib_rocksdb.BaseIterator.seek_for_prev",
    "يمروكس_ليب_روكسدب_أساس_مكرر_التالي": "aimrocks.lib_rocksdb.BaseIterator.next",
    "يمروكس_ليب_روكسدب_أساس_مكرر_جلب": "aimrocks.lib_rocksdb.BaseIterator.get",
    "يمروكس_ليب_روكسدب_أساس_مكرر_سكيب": "aimrocks.lib_rocksdb.BaseIterator.skip",
    "يمروكس_ليب_روكسدب_اكتب_باتش": "aimrocks.lib_rocksdb.WriteBatch",
    "يمروكس_ليب_روكسدب_اكتب_باتش_احذف": "aimrocks.lib_rocksdb.WriteBatch.delete",
    "يمروكس_ليب_روكسدب_اكتب_باتش_احذف_سينجل": "aimrocks.lib_rocksdb.WriteBatch.delete_single",
    "يمروكس_ليب_روكسدب_اكتب_باتش_احذف_مدى": "aimrocks.lib_rocksdb.WriteBatch.delete_range",
    "يمروكس_ليب_روكسدب_اكتب_باتش_امسح": "aimrocks.lib_rocksdb.WriteBatch.clear",
    "يمروكس_ليب_روكسدب_اكتب_باتش_بوت": "aimrocks.lib_rocksdb.WriteBatch.put",
    "يمروكس_ليب_روكسدب_اكتب_باتش_بيانات": "aimrocks.lib_rocksdb.WriteBatch.data",
    "يمروكس_ليب_روكسدب_اكتب_باتش_عدد": "aimrocks.lib_rocksdb.WriteBatch.count",
    "يمروكس_ليب_روكسدب_اكتب_باتش_مكرر": "aimrocks.lib_rocksdb.WriteBatchIterator",
    "يمروكس_ليب_روكسدب_اكتب_باتش_ميرج": "aimrocks.lib_rocksdb.WriteBatch.merge",
    "يمروكس_ليب_روكسدب_باكوب_ينجين": "aimrocks.lib_rocksdb.BackupEngine",
    "يمروكس_ليب_روكسدب_باكوب_ينجين_إنشاء_باكوب": "aimrocks.lib_rocksdb.BackupEngine.create_backup",
    "يمروكس_ليب_روكسدب_باكوب_ينجين_إيقاف_باكوب": "aimrocks.lib_rocksdb.BackupEngine.stop_backup",
    "يمروكس_ليب_روكسدب_باكوب_ينجين_احذف_باكوب": "aimrocks.lib_rocksdb.BackupEngine.delete_backup",
    "يمروكس_ليب_روكسدب_باكوب_ينجين_بورج_ولد_باكوبس": "aimrocks.lib_rocksdb.BackupEngine.purge_old_backups",
    "يمروكس_ليب_روكسدب_باكوب_ينجين_جلب_باكوب_معلومات": "aimrocks.lib_rocksdb.BackupEngine.get_backup_info",
    "يمروكس_ليب_روكسدب_باكوب_ينجين_ريستور_باكوب": "aimrocks.lib_rocksdb.BackupEngine.restore_backup",
    "يمروكس_ليب_روكسدب_باكوب_ينجين_ريستور_لاتيست_باكوب": "aimrocks.lib_rocksdb.BackupEngine.restore_latest_backup",
    "يمروكس_ليب_روكسدب_بلوك_باسيد_تابل_فاكتوري": "aimrocks.lib_rocksdb.BlockBasedTableFactory",
    "يمروكس_ليب_روكسدب_بلين_تابل_فاكتوري": "aimrocks.lib_rocksdb.PlainTableFactory",
    "يمروكس_ليب_روكسدب_بي_LRU_ذاكرة_مؤقتة": "aimrocks.lib_rocksdb.PyLRUCache",
    "يمروكس_ليب_روكسدب_بي_بلوم_صفّي_بوليسي": "aimrocks.lib_rocksdb.PyBloomFilterPolicy",
    "يمروكس_ليب_روكسدب_بي_بلوم_صفّي_بوليسي_إنشاء_صفّي": "aimrocks.lib_rocksdb.PyBloomFilterPolicy.create_filter",
    "يمروكس_ليب_روكسدب_بي_بلوم_صفّي_بوليسي_اسم": "aimrocks.lib_rocksdb.PyBloomFilterPolicy.name",
    "يمروكس_ليب_روكسدب_بي_بلوم_صفّي_بوليسي_مفتاح_مي_طابق": "aimrocks.lib_rocksdb.PyBloomFilterPolicy.key_may_match",
    "يمروكس_ليب_روكسدب_بي_بيتيويس_كومباراتور": "aimrocks.lib_rocksdb.PyBytewiseComparator",
    "يمروكس_ليب_روكسدب_بي_بيتيويس_كومباراتور_اسم": "aimrocks.lib_rocksdb.PyBytewiseComparator.name",
    "يمروكس_ليب_روكسدب_بي_بيتيويس_كومباراتور_كومبار": "aimrocks.lib_rocksdb.PyBytewiseComparator.compare",
    "يمروكس_ليب_روكسدب_بي_تابل_فاكتوري": "aimrocks.lib_rocksdb.PyTableFactory",
    "يمروكس_ليب_روكسدب_بي_جينيريك_صفّي_بوليسي": "aimrocks.lib_rocksdb.PyGenericFilterPolicy",
    "يمروكس_ليب_روكسدب_بي_جينيريك_كومباراتور": "aimrocks.lib_rocksdb.PyGenericComparator",
    "يمروكس_ليب_روكسدب_بي_ذاكرة_مؤقتة": "aimrocks.lib_rocksdb.PyCache",
    "يمروكس_ليب_روكسدب_بي_شريحة_ترانسفورم": "aimrocks.lib_rocksdb.PySliceTransform",
    "يمروكس_ليب_روكسدب_بي_صفّي_بوليسي": "aimrocks.lib_rocksdb.PyFilterPolicy",
    "يمروكس_ليب_روكسدب_بي_كومباراتور": "aimrocks.lib_rocksdb.PyComparator",
    "يمروكس_ليب_روكسدب_بي_ميرج_وبيراتور": "aimrocks.lib_rocksdb.PyMergeOperator",
    "يمروكس_ليب_روكسدب_بي_ميمتابل_فاكتوري": "aimrocks.lib_rocksdb.PyMemtableFactory",
    "يمروكس_ليب_روكسدب_خيارات": "aimrocks.lib_rocksdb.Options",
    "يمروكس_ليب_روكسدب_سكيب_قائمة_ميمتابل_فاكتوري": "aimrocks.lib_rocksdb.SkipListMemtableFactory",
    "يمروكس_ليب_روكسدب_سنابشوت": "aimrocks.lib_rocksdb.Snapshot",
    "يمروكس_ليب_روكسدب_عناصر_مكرر": "aimrocks.lib_rocksdb.ItemsIterator",
    "يمروكس_ليب_روكسدب_فيكتور_ميمتابل_فاكتوري": "aimrocks.lib_rocksdb.VectorMemtableFactory",
    "يمروكس_ليب_روكسدب_قيم_مكرر": "aimrocks.lib_rocksdb.ValuesIterator",
    "يمروكس_ليب_روكسدب_كولومن_فاميلي_خيارات": "aimrocks.lib_rocksdb.ColumnFamilyOptions",
    "يمروكس_ليب_روكسدب_كولومن_فاميلي_هاندل": "aimrocks.lib_rocksdb.ColumnFamilyHandle",
    "يمروكس_ليب_روكسدب_كومباكتيون_بري": "aimrocks.lib_rocksdb.CompactionPri",
    "يمروكس_ليب_روكسدب_كومبريسيون_نوع": "aimrocks.lib_rocksdb.CompressionType",
    "يمروكس_ليب_روكسدب_معكوس_مكرر": "aimrocks.lib_rocksdb.ReversedIterator",
    "يمروكس_ليب_روكسدب_معكوس_مكرر_ابحث": "aimrocks.lib_rocksdb.ReversedIterator.seek",
    "يمروكس_ليب_روكسدب_معكوس_مكرر_ابحث_إلى_آخر": "aimrocks.lib_rocksdb.ReversedIterator.seek_to_last",
    "يمروكس_ليب_روكسدب_معكوس_مكرر_ابحث_إلى_أول": "aimrocks.lib_rocksdb.ReversedIterator.seek_to_first",
    "يمروكس_ليب_روكسدب_معكوس_مكرر_ابحث_فور_بريف": "aimrocks.lib_rocksdb.ReversedIterator.seek_for_prev",
    "يمروكس_ليب_روكسدب_معكوس_مكرر_جلب": "aimrocks.lib_rocksdb.ReversedIterator.get",
    "يمروكس_ليب_روكسدب_مفاتيح_مكرر": "aimrocks.lib_rocksdb.KeysIterator",
    "يمروكس_ليب_روكسدب_مكرر": "aimrocks.lib_rocksdb.Iterator",
    "يمروكس_ليب_روكسدب_مكرر_التالي": "aimrocks.lib_rocksdb.Iterator.next",
    "يمروكس_ليب_روكسدب_مكرر_جلب": "aimrocks.lib_rocksdb.Iterator.get",
    "يمروكس_ليب_روكسدب_مكرر_سكيب": "aimrocks.lib_rocksdb.Iterator.skip",
    "يمروكس_ليب_روكسدب_هاش_سكيب_قائمة_ميمتابل_فاكتوري": "aimrocks.lib_rocksdb.HashSkipListMemtableFactory",
    "يمروكس_ليب_روكسدب_هاش_لينك_قائمة_ميمتابل_فاكتوري": "aimrocks.lib_rocksdb.HashLinkListMemtableFactory",
    "يمروكس_ليب_وتيلس_جلب_تضمين_دير": "aimrocks.lib_utils.get_include_dir",
    "يمروكس_ليب_وتيلس_جلب_ليب_دير": "aimrocks.lib_utils.get_lib_dir",
    "يمروكس_ليب_وتيلس_جلب_ليب_فيلينام": "aimrocks.lib_utils.get_lib_filename",
    "يمروكس_ليب_وتيلس_جلب_ليب_فيليناميس": "aimrocks.lib_utils.get_lib_filenames",
    "يمروكس_ليب_وتيلس_جلب_ليبس": "aimrocks.lib_utils.get_libs",
    "يمروكس_ليب_وتيلس_حمّل_ليب": "aimrocks.lib_utils.load_lib",
    "يمروكس_ليب_وتيلس_حمّل_ليبس": "aimrocks.lib_utils.load_libs",
    "يمروكس_ميرج_وبيراتورس_نص_ألحق_وبيراتور": "aimrocks.merge_operators.StringAppendOperator",
    "يمروكس_ميرج_وبيراتورس_نص_ألحق_وبيراتور_اسم": "aimrocks.merge_operators.StringAppendOperator.name",
    "يمروكس_ميرج_وبيراتورس_نص_ألحق_وبيراتور_ميرج": "aimrocks.merge_operators.StringAppendOperator.merge",
    "يمروكس_ميرج_وبيراتورس_وينت_أضف_وبيراتور": "aimrocks.merge_operators.UintAddOperator",
    "يمروكس_ميرج_وبيراتورس_وينت_أضف_وبيراتور_اسم": "aimrocks.merge_operators.UintAddOperator.name",
    "يمروكس_ميرج_وبيراتورس_وينت_أضف_وبيراتور_ميرج": "aimrocks.merge_operators.UintAddOperator.merge",
    "يمروكس_يرورس_روكس_IO_خطأ": "aimrocks.errors.RocksIOError",
    "يمروكس_يرورس_كوروبتيون": "aimrocks.errors.Corruption",
    "يمروكس_يرورس_ميرج_ين_بروجريس": "aimrocks.errors.MergeInProgress",
    "يمروكس_يرورس_نوت_سوبورتيد": "aimrocks.errors.NotSupported",
    "يمروكس_يرورس_نوت_فاوند": "aimrocks.errors.NotFound",
    "يمروكس_يرورس_ينفاليد_ارجومينت": "aimrocks.errors.InvalidArgument",
    "يمروكس_يرورس_ينكومبليت": "aimrocks.errors.Incomplete",
    "يمروكس_ينتيرفاسيس_اسوسياتيف_ميرج_وبيراتور": "aimrocks.interfaces.AssociativeMergeOperator",
    "يمروكس_ينتيرفاسيس_اسوسياتيف_ميرج_وبيراتور_اسم": "aimrocks.interfaces.AssociativeMergeOperator.name",
    "يمروكس_ينتيرفاسيس_اسوسياتيف_ميرج_وبيراتور_ميرج": "aimrocks.interfaces.AssociativeMergeOperator.merge",
    "يمروكس_ينتيرفاسيس_شريحة_ترانسفورم": "aimrocks.interfaces.SliceTransform",
    "يمروكس_ينتيرفاسيس_شريحة_ترانسفورم_اسم": "aimrocks.interfaces.SliceTransform.name",
    "يمروكس_ينتيرفاسيس_شريحة_ترانسفورم_ترانسفورم": "aimrocks.interfaces.SliceTransform.transform",
    "يمروكس_ينتيرفاسيس_شريحة_ترانسفورم_ين_دومين": "aimrocks.interfaces.SliceTransform.in_domain",
    "يمروكس_ينتيرفاسيس_شريحة_ترانسفورم_ين_مدى": "aimrocks.interfaces.SliceTransform.in_range",
    "يمروكس_ينتيرفاسيس_صفّي_بوليسي": "aimrocks.interfaces.FilterPolicy",
    "يمروكس_ينتيرفاسيس_صفّي_بوليسي_إنشاء_صفّي": "aimrocks.interfaces.FilterPolicy.create_filter",
    "يمروكس_ينتيرفاسيس_صفّي_بوليسي_اسم": "aimrocks.interfaces.FilterPolicy.name",
    "يمروكس_ينتيرفاسيس_صفّي_بوليسي_مفتاح_مي_طابق": "aimrocks.interfaces.FilterPolicy.key_may_match",
    "يمروكس_ينتيرفاسيس_كومباراتور": "aimrocks.interfaces.Comparator",
    "يمروكس_ينتيرفاسيس_كومباراتور_اسم": "aimrocks.interfaces.Comparator.name",
    "يمروكس_ينتيرفاسيس_كومباراتور_كومبار": "aimrocks.interfaces.Comparator.compare",
    "يمروكس_ينتيرفاسيس_ميرج_وبيراتور": "aimrocks.interfaces.MergeOperator",
    "يمروكس_ينتيرفاسيس_ميرج_وبيراتور_اسم": "aimrocks.interfaces.MergeOperator.name",
    "يمروكس_ينتيرفاسيس_ميرج_وبيراتور_بارتيال_ميرج": "aimrocks.interfaces.MergeOperator.partial_merge",
    "يمروكس_ينتيرفاسيس_ميرج_وبيراتور_فول_ميرج": "aimrocks.interfaces.MergeOperator.full_merge",
}

AIMROCKS_CONSTS = {
}

IMPORT_MODULES = ['aimrocks', 'aimrocks.errors', 'aimrocks.interfaces', 'aimrocks.lib_rocksdb', 'aimrocks.lib_utils', 'aimrocks.merge_operators']
IMPORT_CHECK = r"(?<![\w.])(?:aimrocks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIMROCKS_HELP = [
    "# aimrocks - مكتبة aimrocks للغة APL",
]

_AIMROCKS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aimrocks_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIMROCKS_CONSTS:
        return AIMROCKS_CONSTS[word]
    if word in AIMROCKS_FUNCS:
        return AIMROCKS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIMROCKS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIMROCKS_TOKEN.sub(_aimrocks_replace, text)
