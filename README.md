# مكتبة aimrocks للغة APL

مكتبة aimrocks للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aimrocks`.

## التثبيت

```
عمار مكتبة تحميل aimrocks
```

أو من داخل مشروعك:

```apl
استورد aimrocks
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aimrocks`، فلازم تكون متسطبة:

```
pip install aimrocks
```

## الكلمات اللي بتضيفها

**148 عنصراً عربياً** (الدوال: 148، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يمروكس_ليب_روكسدب_DB` | `aimrocks.lib_rocksdb.DB` | دالة |
| `يمروكس_ليب_روكسدب_DB_أسقط_كولومن_فاميلي` | `aimrocks.lib_rocksdb.DB.drop_column_family` | دالة |
| `يمروكس_ليب_روكسدب_DB_أغلق` | `aimrocks.lib_rocksdb.DB.close` | دالة |
| `يمروكس_ليب_روكسدب_DB_إنشاء_كولومن_فاميلي` | `aimrocks.lib_rocksdb.DB.create_column_family` | دالة |
| `يمروكس_ليب_روكسدب_DB_احذف` | `aimrocks.lib_rocksdb.DB.delete` | دالة |
| `يمروكس_ليب_روكسدب_DB_احذف_سينجل` | `aimrocks.lib_rocksdb.DB.delete_single` | دالة |
| `يمروكس_ليب_روكسدب_DB_احذف_مدى` | `aimrocks.lib_rocksdb.DB.delete_range` | دالة |
| `يمروكس_ليب_روكسدب_DB_اكتب` | `aimrocks.lib_rocksdb.DB.write` | دالة |
| `يمروكس_ليب_روكسدب_DB_بوت` | `aimrocks.lib_rocksdb.DB.put` | دالة |
| `يمروكس_ليب_روكسدب_DB_تري_كاتش_وب_ويث_بريماري` | `aimrocks.lib_rocksdb.DB.try_catch_up_with_primary` | دالة |
| `يمروكس_ليب_روكسدب_DB_جلب` | `aimrocks.lib_rocksdb.DB.get` | دالة |
| `يمروكس_ليب_روكسدب_DB_جلب_بروبيرتي` | `aimrocks.lib_rocksdb.DB.get_property` | دالة |
| `يمروكس_ليب_روكسدب_DB_جلب_كولومن_فاميلي` | `aimrocks.lib_rocksdb.DB.get_column_family` | دالة |
| `يمروكس_ليب_روكسدب_DB_جلب_ليف_فيليس_ميتاداتا` | `aimrocks.lib_rocksdb.DB.get_live_files_metadata` | دالة |
| `يمروكس_ليب_روكسدب_DB_سنابشوت` | `aimrocks.lib_rocksdb.DB.snapshot` | دالة |
| `يمروكس_ليب_روكسدب_DB_فلوش` | `aimrocks.lib_rocksdb.DB.flush` | دالة |
| `يمروكس_ليب_روكسدب_DB_فلوش_وال` | `aimrocks.lib_rocksdb.DB.flush_wal` | دالة |
| `يمروكس_ليب_روكسدب_DB_كومباكت_مدى` | `aimrocks.lib_rocksdb.DB.compact_range` | دالة |
| `يمروكس_ليب_روكسدب_DB_مفتاح_مي_يكسيست` | `aimrocks.lib_rocksdb.DB.key_may_exist` | دالة |
| `يمروكس_ليب_روكسدب_DB_مولتي_جلب` | `aimrocks.lib_rocksdb.DB.multi_get` | دالة |
| `يمروكس_ليب_روكسدب_DB_ميرج` | `aimrocks.lib_rocksdb.DB.merge` | دالة |
| `يمروكس_ليب_روكسدب_DB_يتيرسفالويس` | `aimrocks.lib_rocksdb.DB.itersvalues` | دالة |
| `يمروكس_ليب_روكسدب_DB_يتيرسكيس` | `aimrocks.lib_rocksdb.DB.iterskeys` | دالة |
| `يمروكس_ليب_روكسدب_DB_يتيرسيتيمس` | `aimrocks.lib_rocksdb.DB.itersitems` | دالة |
| `يمروكس_ليب_روكسدب_DB_يتيرفالويس` | `aimrocks.lib_rocksdb.DB.itervalues` | دالة |
| `يمروكس_ليب_روكسدب_DB_يتيركيس` | `aimrocks.lib_rocksdb.DB.iterkeys` | دالة |
| `يمروكس_ليب_روكسدب_DB_يتيريتيمس` | `aimrocks.lib_rocksdb.DB.iteritems` | دالة |
| `يمروكس_ليب_روكسدب_IDB` | `aimrocks.lib_rocksdb.IDB` | دالة |
| `يمروكس_ليب_روكسدب_IDB_احذف_سينجل` | `aimrocks.lib_rocksdb.IDB.delete_single` | دالة |
| `يمروكس_ليب_روكسدب_IDB_احذف_مدى` | `aimrocks.lib_rocksdb.IDB.delete_range` | دالة |
| `يمروكس_ليب_روكسدب_IDB_اكتب` | `aimrocks.lib_rocksdb.IDB.write` | دالة |
| `يمروكس_ليب_روكسدب_IDB_بوت` | `aimrocks.lib_rocksdb.IDB.put` | دالة |
| `يمروكس_ليب_روكسدب_IDB_جلب` | `aimrocks.lib_rocksdb.IDB.get` | دالة |
| `يمروكس_ليب_روكسدب_IDB_فلوش` | `aimrocks.lib_rocksdb.IDB.flush` | دالة |
| `يمروكس_ليب_روكسدب_IDB_فلوش_وال` | `aimrocks.lib_rocksdb.IDB.flush_wal` | دالة |
| `يمروكس_ليب_روكسدب_IDB_مفتاح_مي_يكسيست` | `aimrocks.lib_rocksdb.IDB.key_may_exist` | دالة |
| `يمروكس_ليب_روكسدب_IDB_مولتي_جلب` | `aimrocks.lib_rocksdb.IDB.multi_get` | دالة |
| `يمروكس_ليب_روكسدب_IDB_ميرج` | `aimrocks.lib_rocksdb.IDB.merge` | دالة |
| `يمروكس_ليب_روكسدب_IDB_يتيرفالويس` | `aimrocks.lib_rocksdb.IDB.itervalues` | دالة |
| `يمروكس_ليب_روكسدب_IDB_يتيركيس` | `aimrocks.lib_rocksdb.IDB.iterkeys` | دالة |
| `يمروكس_ليب_روكسدب_IDB_يتيريتيمس` | `aimrocks.lib_rocksdb.IDB.iteritems` | دالة |
| `يمروكس_ليب_روكسدب_أساس_مكرر` | `aimrocks.lib_rocksdb.BaseIterator` | دالة |
| `يمروكس_ليب_روكسدب_أساس_مكرر_ابحث` | `aimrocks.lib_rocksdb.BaseIterator.seek` | دالة |
| `يمروكس_ليب_روكسدب_أساس_مكرر_ابحث_إلى_آخر` | `aimrocks.lib_rocksdb.BaseIterator.seek_to_last` | دالة |
| `يمروكس_ليب_روكسدب_أساس_مكرر_ابحث_إلى_أول` | `aimrocks.lib_rocksdb.BaseIterator.seek_to_first` | دالة |
| `يمروكس_ليب_روكسدب_أساس_مكرر_ابحث_فور_بريف` | `aimrocks.lib_rocksdb.BaseIterator.seek_for_prev` | دالة |
| `يمروكس_ليب_روكسدب_أساس_مكرر_التالي` | `aimrocks.lib_rocksdb.BaseIterator.next` | دالة |
| `يمروكس_ليب_روكسدب_أساس_مكرر_جلب` | `aimrocks.lib_rocksdb.BaseIterator.get` | دالة |
| `يمروكس_ليب_روكسدب_أساس_مكرر_سكيب` | `aimrocks.lib_rocksdb.BaseIterator.skip` | دالة |
| `يمروكس_ليب_روكسدب_اكتب_باتش` | `aimrocks.lib_rocksdb.WriteBatch` | دالة |
| `يمروكس_ليب_روكسدب_اكتب_باتش_احذف` | `aimrocks.lib_rocksdb.WriteBatch.delete` | دالة |
| `يمروكس_ليب_روكسدب_اكتب_باتش_احذف_سينجل` | `aimrocks.lib_rocksdb.WriteBatch.delete_single` | دالة |
| `يمروكس_ليب_روكسدب_اكتب_باتش_احذف_مدى` | `aimrocks.lib_rocksdb.WriteBatch.delete_range` | دالة |
| `يمروكس_ليب_روكسدب_اكتب_باتش_امسح` | `aimrocks.lib_rocksdb.WriteBatch.clear` | دالة |
| `يمروكس_ليب_روكسدب_اكتب_باتش_بوت` | `aimrocks.lib_rocksdb.WriteBatch.put` | دالة |
| `يمروكس_ليب_روكسدب_اكتب_باتش_بيانات` | `aimrocks.lib_rocksdb.WriteBatch.data` | دالة |
| `يمروكس_ليب_روكسدب_اكتب_باتش_عدد` | `aimrocks.lib_rocksdb.WriteBatch.count` | دالة |
| `يمروكس_ليب_روكسدب_اكتب_باتش_مكرر` | `aimrocks.lib_rocksdb.WriteBatchIterator` | دالة |
| `يمروكس_ليب_روكسدب_اكتب_باتش_ميرج` | `aimrocks.lib_rocksdb.WriteBatch.merge` | دالة |
| `يمروكس_ليب_روكسدب_باكوب_ينجين` | `aimrocks.lib_rocksdb.BackupEngine` | دالة |
| `يمروكس_ليب_روكسدب_باكوب_ينجين_إنشاء_باكوب` | `aimrocks.lib_rocksdb.BackupEngine.create_backup` | دالة |
| `يمروكس_ليب_روكسدب_باكوب_ينجين_إيقاف_باكوب` | `aimrocks.lib_rocksdb.BackupEngine.stop_backup` | دالة |
| `يمروكس_ليب_روكسدب_باكوب_ينجين_احذف_باكوب` | `aimrocks.lib_rocksdb.BackupEngine.delete_backup` | دالة |
| `يمروكس_ليب_روكسدب_باكوب_ينجين_بورج_ولد_باكوبس` | `aimrocks.lib_rocksdb.BackupEngine.purge_old_backups` | دالة |
| `يمروكس_ليب_روكسدب_باكوب_ينجين_جلب_باكوب_معلومات` | `aimrocks.lib_rocksdb.BackupEngine.get_backup_info` | دالة |
| `يمروكس_ليب_روكسدب_باكوب_ينجين_ريستور_باكوب` | `aimrocks.lib_rocksdb.BackupEngine.restore_backup` | دالة |
| `يمروكس_ليب_روكسدب_باكوب_ينجين_ريستور_لاتيست_باكوب` | `aimrocks.lib_rocksdb.BackupEngine.restore_latest_backup` | دالة |
| `يمروكس_ليب_روكسدب_بلوك_باسيد_تابل_فاكتوري` | `aimrocks.lib_rocksdb.BlockBasedTableFactory` | دالة |
| `يمروكس_ليب_روكسدب_بلين_تابل_فاكتوري` | `aimrocks.lib_rocksdb.PlainTableFactory` | دالة |
| `يمروكس_ليب_روكسدب_بي_LRU_ذاكرة_مؤقتة` | `aimrocks.lib_rocksdb.PyLRUCache` | دالة |
| `يمروكس_ليب_روكسدب_بي_بلوم_صفّي_بوليسي` | `aimrocks.lib_rocksdb.PyBloomFilterPolicy` | دالة |
| `يمروكس_ليب_روكسدب_بي_بلوم_صفّي_بوليسي_إنشاء_صفّي` | `aimrocks.lib_rocksdb.PyBloomFilterPolicy.create_filter` | دالة |
| `يمروكس_ليب_روكسدب_بي_بلوم_صفّي_بوليسي_اسم` | `aimrocks.lib_rocksdb.PyBloomFilterPolicy.name` | دالة |
| `يمروكس_ليب_روكسدب_بي_بلوم_صفّي_بوليسي_مفتاح_مي_طابق` | `aimrocks.lib_rocksdb.PyBloomFilterPolicy.key_may_match` | دالة |
| `يمروكس_ليب_روكسدب_بي_بيتيويس_كومباراتور` | `aimrocks.lib_rocksdb.PyBytewiseComparator` | دالة |
| `يمروكس_ليب_روكسدب_بي_بيتيويس_كومباراتور_اسم` | `aimrocks.lib_rocksdb.PyBytewiseComparator.name` | دالة |
| `يمروكس_ليب_روكسدب_بي_بيتيويس_كومباراتور_كومبار` | `aimrocks.lib_rocksdb.PyBytewiseComparator.compare` | دالة |
| `يمروكس_ليب_روكسدب_بي_تابل_فاكتوري` | `aimrocks.lib_rocksdb.PyTableFactory` | دالة |
| `يمروكس_ليب_روكسدب_بي_جينيريك_صفّي_بوليسي` | `aimrocks.lib_rocksdb.PyGenericFilterPolicy` | دالة |
| `يمروكس_ليب_روكسدب_بي_جينيريك_كومباراتور` | `aimrocks.lib_rocksdb.PyGenericComparator` | دالة |
| `يمروكس_ليب_روكسدب_بي_ذاكرة_مؤقتة` | `aimrocks.lib_rocksdb.PyCache` | دالة |
| `يمروكس_ليب_روكسدب_بي_شريحة_ترانسفورم` | `aimrocks.lib_rocksdb.PySliceTransform` | دالة |
| `يمروكس_ليب_روكسدب_بي_صفّي_بوليسي` | `aimrocks.lib_rocksdb.PyFilterPolicy` | دالة |
| `يمروكس_ليب_روكسدب_بي_كومباراتور` | `aimrocks.lib_rocksdb.PyComparator` | دالة |
| `يمروكس_ليب_روكسدب_بي_ميرج_وبيراتور` | `aimrocks.lib_rocksdb.PyMergeOperator` | دالة |
| `يمروكس_ليب_روكسدب_بي_ميمتابل_فاكتوري` | `aimrocks.lib_rocksdb.PyMemtableFactory` | دالة |
| `يمروكس_ليب_روكسدب_خيارات` | `aimrocks.lib_rocksdb.Options` | دالة |
| `يمروكس_ليب_روكسدب_سكيب_قائمة_ميمتابل_فاكتوري` | `aimrocks.lib_rocksdb.SkipListMemtableFactory` | دالة |
| `يمروكس_ليب_روكسدب_سنابشوت` | `aimrocks.lib_rocksdb.Snapshot` | دالة |
| `يمروكس_ليب_روكسدب_عناصر_مكرر` | `aimrocks.lib_rocksdb.ItemsIterator` | دالة |
| `يمروكس_ليب_روكسدب_فيكتور_ميمتابل_فاكتوري` | `aimrocks.lib_rocksdb.VectorMemtableFactory` | دالة |
| `يمروكس_ليب_روكسدب_قيم_مكرر` | `aimrocks.lib_rocksdb.ValuesIterator` | دالة |
| `يمروكس_ليب_روكسدب_كولومن_فاميلي_خيارات` | `aimrocks.lib_rocksdb.ColumnFamilyOptions` | دالة |
| `يمروكس_ليب_روكسدب_كولومن_فاميلي_هاندل` | `aimrocks.lib_rocksdb.ColumnFamilyHandle` | دالة |
| `يمروكس_ليب_روكسدب_كومباكتيون_بري` | `aimrocks.lib_rocksdb.CompactionPri` | دالة |
| `يمروكس_ليب_روكسدب_كومبريسيون_نوع` | `aimrocks.lib_rocksdb.CompressionType` | دالة |
| `يمروكس_ليب_روكسدب_معكوس_مكرر` | `aimrocks.lib_rocksdb.ReversedIterator` | دالة |
| `يمروكس_ليب_روكسدب_معكوس_مكرر_ابحث` | `aimrocks.lib_rocksdb.ReversedIterator.seek` | دالة |
| `يمروكس_ليب_روكسدب_معكوس_مكرر_ابحث_إلى_آخر` | `aimrocks.lib_rocksdb.ReversedIterator.seek_to_last` | دالة |
| `يمروكس_ليب_روكسدب_معكوس_مكرر_ابحث_إلى_أول` | `aimrocks.lib_rocksdb.ReversedIterator.seek_to_first` | دالة |
| `يمروكس_ليب_روكسدب_معكوس_مكرر_ابحث_فور_بريف` | `aimrocks.lib_rocksdb.ReversedIterator.seek_for_prev` | دالة |
| `يمروكس_ليب_روكسدب_معكوس_مكرر_جلب` | `aimrocks.lib_rocksdb.ReversedIterator.get` | دالة |
| `يمروكس_ليب_روكسدب_مفاتيح_مكرر` | `aimrocks.lib_rocksdb.KeysIterator` | دالة |
| `يمروكس_ليب_روكسدب_مكرر` | `aimrocks.lib_rocksdb.Iterator` | دالة |
| `يمروكس_ليب_روكسدب_مكرر_التالي` | `aimrocks.lib_rocksdb.Iterator.next` | دالة |
| `يمروكس_ليب_روكسدب_مكرر_جلب` | `aimrocks.lib_rocksdb.Iterator.get` | دالة |
| `يمروكس_ليب_روكسدب_مكرر_سكيب` | `aimrocks.lib_rocksdb.Iterator.skip` | دالة |
| `يمروكس_ليب_روكسدب_هاش_سكيب_قائمة_ميمتابل_فاكتوري` | `aimrocks.lib_rocksdb.HashSkipListMemtableFactory` | دالة |
| `يمروكس_ليب_روكسدب_هاش_لينك_قائمة_ميمتابل_فاكتوري` | `aimrocks.lib_rocksdb.HashLinkListMemtableFactory` | دالة |
| `يمروكس_ليب_وتيلس_جلب_تضمين_دير` | `aimrocks.lib_utils.get_include_dir` | دالة |
| `يمروكس_ليب_وتيلس_جلب_ليب_دير` | `aimrocks.lib_utils.get_lib_dir` | دالة |
| `يمروكس_ليب_وتيلس_جلب_ليب_فيلينام` | `aimrocks.lib_utils.get_lib_filename` | دالة |
| `يمروكس_ليب_وتيلس_جلب_ليب_فيليناميس` | `aimrocks.lib_utils.get_lib_filenames` | دالة |
| `يمروكس_ليب_وتيلس_جلب_ليبس` | `aimrocks.lib_utils.get_libs` | دالة |
| `يمروكس_ليب_وتيلس_حمّل_ليب` | `aimrocks.lib_utils.load_lib` | دالة |
| `يمروكس_ليب_وتيلس_حمّل_ليبس` | `aimrocks.lib_utils.load_libs` | دالة |
| `يمروكس_ميرج_وبيراتورس_نص_ألحق_وبيراتور` | `aimrocks.merge_operators.StringAppendOperator` | دالة |
| `يمروكس_ميرج_وبيراتورس_نص_ألحق_وبيراتور_اسم` | `aimrocks.merge_operators.StringAppendOperator.name` | دالة |
| `يمروكس_ميرج_وبيراتورس_نص_ألحق_وبيراتور_ميرج` | `aimrocks.merge_operators.StringAppendOperator.merge` | دالة |
| `يمروكس_ميرج_وبيراتورس_وينت_أضف_وبيراتور` | `aimrocks.merge_operators.UintAddOperator` | دالة |
| `يمروكس_ميرج_وبيراتورس_وينت_أضف_وبيراتور_اسم` | `aimrocks.merge_operators.UintAddOperator.name` | دالة |
| `يمروكس_ميرج_وبيراتورس_وينت_أضف_وبيراتور_ميرج` | `aimrocks.merge_operators.UintAddOperator.merge` | دالة |
| `يمروكس_يرورس_روكس_IO_خطأ` | `aimrocks.errors.RocksIOError` | دالة |
| `يمروكس_يرورس_كوروبتيون` | `aimrocks.errors.Corruption` | دالة |
| `يمروكس_يرورس_ميرج_ين_بروجريس` | `aimrocks.errors.MergeInProgress` | دالة |
| `يمروكس_يرورس_نوت_سوبورتيد` | `aimrocks.errors.NotSupported` | دالة |
| `يمروكس_يرورس_نوت_فاوند` | `aimrocks.errors.NotFound` | دالة |
| `يمروكس_يرورس_ينفاليد_ارجومينت` | `aimrocks.errors.InvalidArgument` | دالة |
| `يمروكس_يرورس_ينكومبليت` | `aimrocks.errors.Incomplete` | دالة |
| `يمروكس_ينتيرفاسيس_اسوسياتيف_ميرج_وبيراتور` | `aimrocks.interfaces.AssociativeMergeOperator` | دالة |
| `يمروكس_ينتيرفاسيس_اسوسياتيف_ميرج_وبيراتور_اسم` | `aimrocks.interfaces.AssociativeMergeOperator.name` | دالة |
| `يمروكس_ينتيرفاسيس_اسوسياتيف_ميرج_وبيراتور_ميرج` | `aimrocks.interfaces.AssociativeMergeOperator.merge` | دالة |
| `يمروكس_ينتيرفاسيس_شريحة_ترانسفورم` | `aimrocks.interfaces.SliceTransform` | دالة |
| `يمروكس_ينتيرفاسيس_شريحة_ترانسفورم_اسم` | `aimrocks.interfaces.SliceTransform.name` | دالة |
| `يمروكس_ينتيرفاسيس_شريحة_ترانسفورم_ترانسفورم` | `aimrocks.interfaces.SliceTransform.transform` | دالة |
| `يمروكس_ينتيرفاسيس_شريحة_ترانسفورم_ين_دومين` | `aimrocks.interfaces.SliceTransform.in_domain` | دالة |
| `يمروكس_ينتيرفاسيس_شريحة_ترانسفورم_ين_مدى` | `aimrocks.interfaces.SliceTransform.in_range` | دالة |
| `يمروكس_ينتيرفاسيس_صفّي_بوليسي` | `aimrocks.interfaces.FilterPolicy` | دالة |
| `يمروكس_ينتيرفاسيس_صفّي_بوليسي_إنشاء_صفّي` | `aimrocks.interfaces.FilterPolicy.create_filter` | دالة |
| `يمروكس_ينتيرفاسيس_صفّي_بوليسي_اسم` | `aimrocks.interfaces.FilterPolicy.name` | دالة |
| `يمروكس_ينتيرفاسيس_صفّي_بوليسي_مفتاح_مي_طابق` | `aimrocks.interfaces.FilterPolicy.key_may_match` | دالة |
| `يمروكس_ينتيرفاسيس_كومباراتور` | `aimrocks.interfaces.Comparator` | دالة |
| `يمروكس_ينتيرفاسيس_كومباراتور_اسم` | `aimrocks.interfaces.Comparator.name` | دالة |
| `يمروكس_ينتيرفاسيس_كومباراتور_كومبار` | `aimrocks.interfaces.Comparator.compare` | دالة |
| `يمروكس_ينتيرفاسيس_ميرج_وبيراتور` | `aimrocks.interfaces.MergeOperator` | دالة |
| `يمروكس_ينتيرفاسيس_ميرج_وبيراتور_اسم` | `aimrocks.interfaces.MergeOperator.name` | دالة |
| `يمروكس_ينتيرفاسيس_ميرج_وبيراتور_بارتيال_ميرج` | `aimrocks.interfaces.MergeOperator.partial_merge` | دالة |
| `يمروكس_ينتيرفاسيس_ميرج_وبيراتور_فول_ميرج` | `aimrocks.interfaces.MergeOperator.full_merge` | دالة |
