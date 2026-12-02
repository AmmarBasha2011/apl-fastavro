# مكتبة fastavro للغة APL

Avro سريع. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastavro`.

## التثبيت

```
عمار مكتبة تحميل fastavro
```

أو من داخل مشروعك:

```apl
استورد fastavro
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fastavro`، فلازم تكون متسطبة:

```
pip install fastavro
```

## الكلمات اللي بتضيفها

**158 عنصراً عربياً** (الدوال: 136، الثوابت: 22).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاست_أفرو_جسون_اقرأ_جسون_ريدير` | `fastavro.json_read.json_reader` | دالة |
| `فاست_أفرو_جسون_اكتب_جسون_وريتير` | `fastavro.json_write.json_writer` | دالة |
| `فاست_أفرو_ريبوسيتوري_أساس_ستشيما_ريبوسيتوري_خطأ` | `fastavro.repository.base.SchemaRepositoryError` | دالة |
| `فاست_أفرو_ريبوسيتوري_أساس_مجرد_ستشيما_ريبوسيتوري` | `fastavro.repository.base.AbstractSchemaRepository` | دالة |
| `فاست_أفرو_ريبوسيتوري_أساس_مجرد_ستشيما_ريبوسيتوري_حمّل` | `fastavro.repository.base.AbstractSchemaRepository.load` | دالة |
| `فاست_أفرو_ريبوسيتوري_فلات_قاموس_فلات_قاموس_ريبوسيتوري` | `fastavro.repository.flat_dict.FlatDictRepository` | دالة |
| `فاست_أفرو_ريبوسيتوري_فلات_قاموس_فلات_قاموس_ريبوسيتوري_حمّل` | `fastavro.repository.flat_dict.FlatDictRepository.load` | دالة |
| `فاست_أفرو_وتيلس_انونيميز_ستشيما` | `fastavro.utils.anonymize_schema` | دالة |
| `فاست_أفرو_وتيلس_انونيميز_فيلد` | `fastavro.utils.anonymize_field` | دالة |
| `فاست_أفرو_وتيلس_جين_بيانات` | `fastavro.utils.gen_data` | دالة |
| `فاست_أفرو_وتيلس_جينيرات_كثير` | `fastavro.utils.generate_many` | دالة |
| `فاست_أفرو_وتيلس_جينيرات_واحد` | `fastavro.utils.generate_one` | دالة |
| `فاست_أفرو_يو_بارسير_بارسير` | `fastavro.io.parser.Parser` | دالة |
| `فاست_أفرو_يو_بارسير_بارسير_ادفانك` | `fastavro.io.parser.Parser.advance` | دالة |
| `فاست_أفرو_يو_بارسير_بارسير_اسحب_سيمبول` | `fastavro.io.parser.Parser.pop_symbol` | دالة |
| `فاست_أفرو_يو_بارسير_بارسير_بارس` | `fastavro.io.parser.Parser.parse` | دالة |
| `فاست_أفرو_يو_بارسير_بارسير_بوش_سيمبول` | `fastavro.io.parser.Parser.push_symbol` | دالة |
| `فاست_أفرو_يو_بارسير_بارسير_درين_اكتيونس` | `fastavro.io.parser.Parser.drain_actions` | دالة |
| `فاست_أفرو_يو_بارسير_بارسير_فلوش` | `fastavro.io.parser.Parser.flush` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير` | `fastavro.io.binary_decoder.BinaryDecoder` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_اري_بدء` | `fastavro.io.binary_decoder.BinaryDecoder.read_array_start` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_اري_نهاية` | `fastavro.io.binary_decoder.BinaryDecoder.read_array_end` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_بايتات` | `fastavro.io.binary_decoder.BinaryDecoder.read_bytes` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_بولين` | `fastavro.io.binary_decoder.BinaryDecoder.read_boolean` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_ثابت` | `fastavro.io.binary_decoder.BinaryDecoder.read_fixed` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_داوبل` | `fastavro.io.binary_decoder.BinaryDecoder.read_double` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_صحيح` | `fastavro.io.binary_decoder.BinaryDecoder.read_int` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_طبّق_بدء` | `fastavro.io.binary_decoder.BinaryDecoder.read_map_start` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_طبّق_نهاية` | `fastavro.io.binary_decoder.BinaryDecoder.read_map_end` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_عشري` | `fastavro.io.binary_decoder.BinaryDecoder.read_float` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_فهرس` | `fastavro.io.binary_decoder.BinaryDecoder.read_index` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_نول` | `fastavro.io.binary_decoder.BinaryDecoder.read_null` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_وتف_8` | `fastavro.io.binary_decoder.BinaryDecoder.read_utf8` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_ينوم` | `fastavro.io.binary_decoder.BinaryDecoder.read_enum` | دالة |
| `فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_تكرار_اري` | `fastavro.io.binary_decoder.BinaryDecoder.iter_array` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير` | `fastavro.io.binary_encoder.BinaryEncoder` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_اري_بدء` | `fastavro.io.binary_encoder.BinaryEncoder.write_array_start` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_اري_نهاية` | `fastavro.io.binary_encoder.BinaryEncoder.write_array_end` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_بايتات` | `fastavro.io.binary_encoder.BinaryEncoder.write_bytes` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_بولين` | `fastavro.io.binary_encoder.BinaryEncoder.write_boolean` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_ثابت` | `fastavro.io.binary_encoder.BinaryEncoder.write_fixed` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_داوبل` | `fastavro.io.binary_encoder.BinaryEncoder.write_double` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_صحيح` | `fastavro.io.binary_encoder.BinaryEncoder.write_int` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_طبّق_بدء` | `fastavro.io.binary_encoder.BinaryEncoder.write_map_start` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_طبّق_نهاية` | `fastavro.io.binary_encoder.BinaryEncoder.write_map_end` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_عشري` | `fastavro.io.binary_encoder.BinaryEncoder.write_float` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_عنصر_عدد` | `fastavro.io.binary_encoder.BinaryEncoder.write_item_count` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_فهرس` | `fastavro.io.binary_encoder.BinaryEncoder.write_index` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_كرك_32` | `fastavro.io.binary_encoder.BinaryEncoder.write_crc32` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_نول` | `fastavro.io.binary_encoder.BinaryEncoder.write_null` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_وتف_8` | `fastavro.io.binary_encoder.BinaryEncoder.write_utf8` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_ينوم` | `fastavro.io.binary_encoder.BinaryEncoder.write_enum` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_فلوش` | `fastavro.io.binary_encoder.BinaryEncoder.flush` | دالة |
| `فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_نهاية_عنصر` | `fastavro.io.binary_encoder.BinaryEncoder.end_item` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير` | `fastavro.io.json_decoder.AvroJSONDecoder` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_اري_بدء` | `fastavro.io.json_decoder.AvroJSONDecoder.read_array_start` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_اري_نهاية` | `fastavro.io.json_decoder.AvroJSONDecoder.read_array_end` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_بايتات` | `fastavro.io.json_decoder.AvroJSONDecoder.read_bytes` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_بولين` | `fastavro.io.json_decoder.AvroJSONDecoder.read_boolean` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_ثابت` | `fastavro.io.json_decoder.AvroJSONDecoder.read_fixed` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_داوبل` | `fastavro.io.json_decoder.AvroJSONDecoder.read_double` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_صحيح` | `fastavro.io.json_decoder.AvroJSONDecoder.read_int` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_طبّق_بدء` | `fastavro.io.json_decoder.AvroJSONDecoder.read_map_start` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_طبّق_نهاية` | `fastavro.io.json_decoder.AvroJSONDecoder.read_map_end` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_عشري` | `fastavro.io.json_decoder.AvroJSONDecoder.read_float` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_فهرس` | `fastavro.io.json_decoder.AvroJSONDecoder.read_index` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_قيمة` | `fastavro.io.json_decoder.AvroJSONDecoder.read_value` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_لونج` | `fastavro.io.json_decoder.AvroJSONDecoder.read_long` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_نول` | `fastavro.io.json_decoder.AvroJSONDecoder.read_null` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_وبجيكت_مفتاح` | `fastavro.io.json_decoder.AvroJSONDecoder.read_object_key` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_وتف_8` | `fastavro.io.json_decoder.AvroJSONDecoder.read_utf8` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_ينوم` | `fastavro.io.json_decoder.AvroJSONDecoder.read_enum` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_تكرار_اري` | `fastavro.io.json_decoder.AvroJSONDecoder.iter_array` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_تكرار_طبّق` | `fastavro.io.json_decoder.AvroJSONDecoder.iter_map` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_درين` | `fastavro.io.json_decoder.AvroJSONDecoder.drain` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_دو_اكتيون` | `fastavro.io.json_decoder.AvroJSONDecoder.do_action` | دالة |
| `فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_كونفيجور` | `fastavro.io.json_decoder.AvroJSONDecoder.configure` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير` | `fastavro.io.json_encoder.AvroJSONEncoder` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_اري_بدء` | `fastavro.io.json_encoder.AvroJSONEncoder.write_array_start` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_اري_نهاية` | `fastavro.io.json_encoder.AvroJSONEncoder.write_array_end` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_بايتات` | `fastavro.io.json_encoder.AvroJSONEncoder.write_bytes` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_بوفير` | `fastavro.io.json_encoder.AvroJSONEncoder.write_buffer` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_بولين` | `fastavro.io.json_encoder.AvroJSONEncoder.write_boolean` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_ثابت` | `fastavro.io.json_encoder.AvroJSONEncoder.write_fixed` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_داوبل` | `fastavro.io.json_encoder.AvroJSONEncoder.write_double` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_صحيح` | `fastavro.io.json_encoder.AvroJSONEncoder.write_int` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_طبّق_بدء` | `fastavro.io.json_encoder.AvroJSONEncoder.write_map_start` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_طبّق_نهاية` | `fastavro.io.json_encoder.AvroJSONEncoder.write_map_end` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_عشري` | `fastavro.io.json_encoder.AvroJSONEncoder.write_float` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_عنصر_عدد` | `fastavro.io.json_encoder.AvroJSONEncoder.write_item_count` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_فهرس` | `fastavro.io.json_encoder.AvroJSONEncoder.write_index` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_قيمة` | `fastavro.io.json_encoder.AvroJSONEncoder.write_value` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_لونج` | `fastavro.io.json_encoder.AvroJSONEncoder.write_long` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_نول` | `fastavro.io.json_encoder.AvroJSONEncoder.write_null` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_وبجيكت_بدء` | `fastavro.io.json_encoder.AvroJSONEncoder.write_object_start` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_وبجيكت_مفتاح` | `fastavro.io.json_encoder.AvroJSONEncoder.write_object_key` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_وبجيكت_نهاية` | `fastavro.io.json_encoder.AvroJSONEncoder.write_object_end` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_وتف_8` | `fastavro.io.json_encoder.AvroJSONEncoder.write_utf8` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_ينوم` | `fastavro.io.json_encoder.AvroJSONEncoder.write_enum` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_دو_اكتيون` | `fastavro.io.json_encoder.AvroJSONEncoder.do_action` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_فلوش` | `fastavro.io.json_encoder.AvroJSONEncoder.flush` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_كونفيجور` | `fastavro.io.json_encoder.AvroJSONEncoder.configure` | دالة |
| `فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_نهاية_عنصر` | `fastavro.io.json_encoder.AvroJSONEncoder.end_item` | دالة |
| `فاست_أفرو_يو_سيمبولس_اتحاد` | `fastavro.io.symbols.Union` | دالة |
| `فاست_أفرو_يو_سيمبولس_اتحاد_نهاية` | `fastavro.io.symbols.UnionEnd` | دالة |
| `فاست_أفرو_يو_سيمبولس_اري_بدء` | `fastavro.io.symbols.ArrayStart` | دالة |
| `فاست_أفرو_يو_سيمبولس_اري_نهاية` | `fastavro.io.symbols.ArrayEnd` | دالة |
| `فاست_أفرو_يو_سيمبولس_اكتيون` | `fastavro.io.symbols.Action` | دالة |
| `فاست_أفرو_يو_سيمبولس_التيرناتيف` | `fastavro.io.symbols.Alternative` | دالة |
| `فاست_أفرو_يو_سيمبولس_التيرناتيف_جلب_سيمبول` | `fastavro.io.symbols.Alternative.get_symbol` | دالة |
| `فاست_أفرو_يو_سيمبولس_التيرناتيف_جلب_لابيل` | `fastavro.io.symbols.Alternative.get_label` | دالة |
| `فاست_أفرو_يو_سيمبولس_بايتات` | `fastavro.io.symbols.Bytes` | دالة |
| `فاست_أفرو_يو_سيمبولس_بولين` | `fastavro.io.symbols.Boolean` | دالة |
| `فاست_أفرو_يو_سيمبولس_تسلسل` | `fastavro.io.symbols.Sequence` | دالة |
| `فاست_أفرو_يو_سيمبولس_تيرمينال` | `fastavro.io.symbols.Terminal` | دالة |
| `فاست_أفرو_يو_سيمبولس_ثابت` | `fastavro.io.symbols.Fixed` | دالة |
| `فاست_أفرو_يو_سيمبولس_داوبل` | `fastavro.io.symbols.Double` | دالة |
| `فاست_أفرو_يو_سيمبولس_روت` | `fastavro.io.symbols.Root` | دالة |
| `فاست_أفرو_يو_سيمبولس_ريبيتير` | `fastavro.io.symbols.Repeater` | دالة |
| `فاست_أفرو_يو_سيمبولس_ريكورد_بدء` | `fastavro.io.symbols.RecordStart` | دالة |
| `فاست_أفرو_يو_سيمبولس_ريكورد_نهاية` | `fastavro.io.symbols.RecordEnd` | دالة |
| `فاست_أفرو_يو_سيمبولس_سيمبول` | `fastavro.io.symbols.Symbol` | دالة |
| `فاست_أفرو_يو_سيمبولس_سيمبول_جلب_افتراضي` | `fastavro.io.symbols.Symbol.get_default` | دالة |
| `فاست_أفرو_يو_سيمبولس_صحيح` | `fastavro.io.symbols.Int` | دالة |
| `فاست_أفرو_يو_سيمبولس_طبّق_بدء` | `fastavro.io.symbols.MapStart` | دالة |
| `فاست_أفرو_يو_سيمبولس_طبّق_مفتاح_ماركير` | `fastavro.io.symbols.MapKeyMarker` | دالة |
| `فاست_أفرو_يو_سيمبولس_طبّق_نهاية` | `fastavro.io.symbols.MapEnd` | دالة |
| `فاست_أفرو_يو_سيمبولس_عشري` | `fastavro.io.symbols.Float` | دالة |
| `فاست_أفرو_يو_سيمبولس_عنصر_نهاية` | `fastavro.io.symbols.ItemEnd` | دالة |
| `فاست_أفرو_يو_سيمبولس_فيلد_بدء` | `fastavro.io.symbols.FieldStart` | دالة |
| `فاست_أفرو_يو_سيمبولس_فيلد_نهاية` | `fastavro.io.symbols.FieldEnd` | دالة |
| `فاست_أفرو_يو_سيمبولس_لونج` | `fastavro.io.symbols.Long` | دالة |
| `فاست_أفرو_يو_سيمبولس_نص` | `fastavro.io.symbols.String` | دالة |
| `فاست_أفرو_يو_سيمبولس_نول` | `fastavro.io.symbols.Null` | دالة |
| `فاست_أفرو_يو_سيمبولس_ينوم` | `fastavro.io.symbols.Enum` | دالة |
| `فاست_أفرو_يو_سيمبولس_ينوم_لابيلس` | `fastavro.io.symbols.EnumLabels` | دالة |
| `فاست_أفرو_اقرأ_MAGIC` | `fastavro.read.MAGIC` | ثابت |
| `فاست_أفرو_اقرأ_SYNC_SIZE` | `fastavro.read.SYNC_SIZE` | ثابت |
| `فاست_أفرو_كونست_DAYS_SHIFT` | `fastavro.const.DAYS_SHIFT` | ثابت |
| `فاست_أفرو_كونست_INT_MAX_VALUE` | `fastavro.const.INT_MAX_VALUE` | ثابت |
| `فاست_أفرو_كونست_INT_MIN_VALUE` | `fastavro.const.INT_MIN_VALUE` | ثابت |
| `فاست_أفرو_كونست_LONG_MAX_VALUE` | `fastavro.const.LONG_MAX_VALUE` | ثابت |
| `فاست_أفرو_كونست_LONG_MIN_VALUE` | `fastavro.const.LONG_MIN_VALUE` | ثابت |
| `فاست_أفرو_كونست_MCS_PER_HOUR` | `fastavro.const.MCS_PER_HOUR` | ثابت |
| `فاست_أفرو_كونست_MCS_PER_ثانية` | `fastavro.const.MCS_PER_SECOND` | ثابت |
| `فاست_أفرو_كونست_MCS_PER_دقيقة` | `fastavro.const.MCS_PER_MINUTE` | ثابت |
| `فاست_أفرو_كونست_MLS_PER_HOUR` | `fastavro.const.MLS_PER_HOUR` | ثابت |
| `فاست_أفرو_كونست_MLS_PER_ثانية` | `fastavro.const.MLS_PER_SECOND` | ثابت |
| `فاست_أفرو_كونست_MLS_PER_دقيقة` | `fastavro.const.MLS_PER_MINUTE` | ثابت |
| `فاست_أفرو_وتيلس_DAYS_SHIFT` | `fastavro.utils.DAYS_SHIFT` | ثابت |
| `فاست_أفرو_وتيلس_INT_MAX_VALUE` | `fastavro.utils.INT_MAX_VALUE` | ثابت |
| `فاست_أفرو_وتيلس_INT_MIN_VALUE` | `fastavro.utils.INT_MIN_VALUE` | ثابت |
| `فاست_أفرو_وتيلس_LONG_MAX_VALUE` | `fastavro.utils.LONG_MAX_VALUE` | ثابت |
| `فاست_أفرو_وتيلس_LONG_MIN_VALUE` | `fastavro.utils.LONG_MIN_VALUE` | ثابت |
| `فاست_أفرو_وتيلس_MAX_تيميستامب_ميكروس` | `fastavro.utils.MAX_TIMESTAMP_MICROS` | ثابت |
| `فاست_أفرو_وتيلس_MAX_تيميستامب_ميليس` | `fastavro.utils.MAX_TIMESTAMP_MILLIS` | ثابت |
| `فاست_أفرو_وتيلس_MCS_PER_HOUR` | `fastavro.utils.MCS_PER_HOUR` | ثابت |
| `فاست_أفرو_وتيلس_MLS_PER_HOUR` | `fastavro.utils.MLS_PER_HOUR` | ثابت |
