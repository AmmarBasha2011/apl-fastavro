"""مولّد تلقائياً — مكتبة fastavro لـ APL.

Avro سريع.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastavro، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAVRO_FUNCS = {
    "فاست_أفرو_جسون_اقرأ_جسون_ريدير": "fastavro.json_read.json_reader",
    "فاست_أفرو_جسون_اكتب_جسون_وريتير": "fastavro.json_write.json_writer",
    "فاست_أفرو_ريبوسيتوري_أساس_ستشيما_ريبوسيتوري_خطأ": "fastavro.repository.base.SchemaRepositoryError",
    "فاست_أفرو_ريبوسيتوري_أساس_مجرد_ستشيما_ريبوسيتوري": "fastavro.repository.base.AbstractSchemaRepository",
    "فاست_أفرو_ريبوسيتوري_أساس_مجرد_ستشيما_ريبوسيتوري_حمّل": "fastavro.repository.base.AbstractSchemaRepository.load",
    "فاست_أفرو_ريبوسيتوري_فلات_قاموس_فلات_قاموس_ريبوسيتوري": "fastavro.repository.flat_dict.FlatDictRepository",
    "فاست_أفرو_ريبوسيتوري_فلات_قاموس_فلات_قاموس_ريبوسيتوري_حمّل": "fastavro.repository.flat_dict.FlatDictRepository.load",
    "فاست_أفرو_وتيلس_انونيميز_ستشيما": "fastavro.utils.anonymize_schema",
    "فاست_أفرو_وتيلس_انونيميز_فيلد": "fastavro.utils.anonymize_field",
    "فاست_أفرو_وتيلس_جين_بيانات": "fastavro.utils.gen_data",
    "فاست_أفرو_وتيلس_جينيرات_كثير": "fastavro.utils.generate_many",
    "فاست_أفرو_وتيلس_جينيرات_واحد": "fastavro.utils.generate_one",
    "فاست_أفرو_يو_بارسير_بارسير": "fastavro.io.parser.Parser",
    "فاست_أفرو_يو_بارسير_بارسير_ادفانك": "fastavro.io.parser.Parser.advance",
    "فاست_أفرو_يو_بارسير_بارسير_اسحب_سيمبول": "fastavro.io.parser.Parser.pop_symbol",
    "فاست_أفرو_يو_بارسير_بارسير_بارس": "fastavro.io.parser.Parser.parse",
    "فاست_أفرو_يو_بارسير_بارسير_بوش_سيمبول": "fastavro.io.parser.Parser.push_symbol",
    "فاست_أفرو_يو_بارسير_بارسير_درين_اكتيونس": "fastavro.io.parser.Parser.drain_actions",
    "فاست_أفرو_يو_بارسير_بارسير_فلوش": "fastavro.io.parser.Parser.flush",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير": "fastavro.io.binary_decoder.BinaryDecoder",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_اري_بدء": "fastavro.io.binary_decoder.BinaryDecoder.read_array_start",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_اري_نهاية": "fastavro.io.binary_decoder.BinaryDecoder.read_array_end",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_بايتات": "fastavro.io.binary_decoder.BinaryDecoder.read_bytes",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_بولين": "fastavro.io.binary_decoder.BinaryDecoder.read_boolean",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_ثابت": "fastavro.io.binary_decoder.BinaryDecoder.read_fixed",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_داوبل": "fastavro.io.binary_decoder.BinaryDecoder.read_double",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_صحيح": "fastavro.io.binary_decoder.BinaryDecoder.read_int",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_طبّق_بدء": "fastavro.io.binary_decoder.BinaryDecoder.read_map_start",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_طبّق_نهاية": "fastavro.io.binary_decoder.BinaryDecoder.read_map_end",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_عشري": "fastavro.io.binary_decoder.BinaryDecoder.read_float",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_فهرس": "fastavro.io.binary_decoder.BinaryDecoder.read_index",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_نول": "fastavro.io.binary_decoder.BinaryDecoder.read_null",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_وتف_8": "fastavro.io.binary_decoder.BinaryDecoder.read_utf8",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_اقرأ_ينوم": "fastavro.io.binary_decoder.BinaryDecoder.read_enum",
    "فاست_أفرو_يو_بيناري_ديكودير_بيناري_ديكودير_تكرار_اري": "fastavro.io.binary_decoder.BinaryDecoder.iter_array",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير": "fastavro.io.binary_encoder.BinaryEncoder",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_اري_بدء": "fastavro.io.binary_encoder.BinaryEncoder.write_array_start",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_اري_نهاية": "fastavro.io.binary_encoder.BinaryEncoder.write_array_end",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_بايتات": "fastavro.io.binary_encoder.BinaryEncoder.write_bytes",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_بولين": "fastavro.io.binary_encoder.BinaryEncoder.write_boolean",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_ثابت": "fastavro.io.binary_encoder.BinaryEncoder.write_fixed",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_داوبل": "fastavro.io.binary_encoder.BinaryEncoder.write_double",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_صحيح": "fastavro.io.binary_encoder.BinaryEncoder.write_int",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_طبّق_بدء": "fastavro.io.binary_encoder.BinaryEncoder.write_map_start",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_طبّق_نهاية": "fastavro.io.binary_encoder.BinaryEncoder.write_map_end",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_عشري": "fastavro.io.binary_encoder.BinaryEncoder.write_float",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_عنصر_عدد": "fastavro.io.binary_encoder.BinaryEncoder.write_item_count",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_فهرس": "fastavro.io.binary_encoder.BinaryEncoder.write_index",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_كرك_32": "fastavro.io.binary_encoder.BinaryEncoder.write_crc32",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_نول": "fastavro.io.binary_encoder.BinaryEncoder.write_null",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_وتف_8": "fastavro.io.binary_encoder.BinaryEncoder.write_utf8",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_اكتب_ينوم": "fastavro.io.binary_encoder.BinaryEncoder.write_enum",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_فلوش": "fastavro.io.binary_encoder.BinaryEncoder.flush",
    "فاست_أفرو_يو_بيناري_ينكودير_بيناري_ينكودير_نهاية_عنصر": "fastavro.io.binary_encoder.BinaryEncoder.end_item",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير": "fastavro.io.json_decoder.AvroJSONDecoder",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_اري_بدء": "fastavro.io.json_decoder.AvroJSONDecoder.read_array_start",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_اري_نهاية": "fastavro.io.json_decoder.AvroJSONDecoder.read_array_end",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_بايتات": "fastavro.io.json_decoder.AvroJSONDecoder.read_bytes",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_بولين": "fastavro.io.json_decoder.AvroJSONDecoder.read_boolean",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_ثابت": "fastavro.io.json_decoder.AvroJSONDecoder.read_fixed",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_داوبل": "fastavro.io.json_decoder.AvroJSONDecoder.read_double",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_صحيح": "fastavro.io.json_decoder.AvroJSONDecoder.read_int",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_طبّق_بدء": "fastavro.io.json_decoder.AvroJSONDecoder.read_map_start",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_طبّق_نهاية": "fastavro.io.json_decoder.AvroJSONDecoder.read_map_end",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_عشري": "fastavro.io.json_decoder.AvroJSONDecoder.read_float",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_فهرس": "fastavro.io.json_decoder.AvroJSONDecoder.read_index",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_قيمة": "fastavro.io.json_decoder.AvroJSONDecoder.read_value",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_لونج": "fastavro.io.json_decoder.AvroJSONDecoder.read_long",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_نول": "fastavro.io.json_decoder.AvroJSONDecoder.read_null",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_وبجيكت_مفتاح": "fastavro.io.json_decoder.AvroJSONDecoder.read_object_key",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_وتف_8": "fastavro.io.json_decoder.AvroJSONDecoder.read_utf8",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_اقرأ_ينوم": "fastavro.io.json_decoder.AvroJSONDecoder.read_enum",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_تكرار_اري": "fastavro.io.json_decoder.AvroJSONDecoder.iter_array",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_تكرار_طبّق": "fastavro.io.json_decoder.AvroJSONDecoder.iter_map",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_درين": "fastavro.io.json_decoder.AvroJSONDecoder.drain",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_دو_اكتيون": "fastavro.io.json_decoder.AvroJSONDecoder.do_action",
    "فاست_أفرو_يو_جسون_ديكودير_افرو_JSON_ديكودير_كونفيجور": "fastavro.io.json_decoder.AvroJSONDecoder.configure",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير": "fastavro.io.json_encoder.AvroJSONEncoder",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_اري_بدء": "fastavro.io.json_encoder.AvroJSONEncoder.write_array_start",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_اري_نهاية": "fastavro.io.json_encoder.AvroJSONEncoder.write_array_end",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_بايتات": "fastavro.io.json_encoder.AvroJSONEncoder.write_bytes",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_بوفير": "fastavro.io.json_encoder.AvroJSONEncoder.write_buffer",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_بولين": "fastavro.io.json_encoder.AvroJSONEncoder.write_boolean",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_ثابت": "fastavro.io.json_encoder.AvroJSONEncoder.write_fixed",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_داوبل": "fastavro.io.json_encoder.AvroJSONEncoder.write_double",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_صحيح": "fastavro.io.json_encoder.AvroJSONEncoder.write_int",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_طبّق_بدء": "fastavro.io.json_encoder.AvroJSONEncoder.write_map_start",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_طبّق_نهاية": "fastavro.io.json_encoder.AvroJSONEncoder.write_map_end",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_عشري": "fastavro.io.json_encoder.AvroJSONEncoder.write_float",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_عنصر_عدد": "fastavro.io.json_encoder.AvroJSONEncoder.write_item_count",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_فهرس": "fastavro.io.json_encoder.AvroJSONEncoder.write_index",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_قيمة": "fastavro.io.json_encoder.AvroJSONEncoder.write_value",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_لونج": "fastavro.io.json_encoder.AvroJSONEncoder.write_long",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_نول": "fastavro.io.json_encoder.AvroJSONEncoder.write_null",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_وبجيكت_بدء": "fastavro.io.json_encoder.AvroJSONEncoder.write_object_start",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_وبجيكت_مفتاح": "fastavro.io.json_encoder.AvroJSONEncoder.write_object_key",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_وبجيكت_نهاية": "fastavro.io.json_encoder.AvroJSONEncoder.write_object_end",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_وتف_8": "fastavro.io.json_encoder.AvroJSONEncoder.write_utf8",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_اكتب_ينوم": "fastavro.io.json_encoder.AvroJSONEncoder.write_enum",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_دو_اكتيون": "fastavro.io.json_encoder.AvroJSONEncoder.do_action",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_فلوش": "fastavro.io.json_encoder.AvroJSONEncoder.flush",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_كونفيجور": "fastavro.io.json_encoder.AvroJSONEncoder.configure",
    "فاست_أفرو_يو_جسون_ينكودير_افرو_JSON_ينكودير_نهاية_عنصر": "fastavro.io.json_encoder.AvroJSONEncoder.end_item",
    "فاست_أفرو_يو_سيمبولس_اتحاد": "fastavro.io.symbols.Union",
    "فاست_أفرو_يو_سيمبولس_اتحاد_نهاية": "fastavro.io.symbols.UnionEnd",
    "فاست_أفرو_يو_سيمبولس_اري_بدء": "fastavro.io.symbols.ArrayStart",
    "فاست_أفرو_يو_سيمبولس_اري_نهاية": "fastavro.io.symbols.ArrayEnd",
    "فاست_أفرو_يو_سيمبولس_اكتيون": "fastavro.io.symbols.Action",
    "فاست_أفرو_يو_سيمبولس_التيرناتيف": "fastavro.io.symbols.Alternative",
    "فاست_أفرو_يو_سيمبولس_التيرناتيف_جلب_سيمبول": "fastavro.io.symbols.Alternative.get_symbol",
    "فاست_أفرو_يو_سيمبولس_التيرناتيف_جلب_لابيل": "fastavro.io.symbols.Alternative.get_label",
    "فاست_أفرو_يو_سيمبولس_بايتات": "fastavro.io.symbols.Bytes",
    "فاست_أفرو_يو_سيمبولس_بولين": "fastavro.io.symbols.Boolean",
    "فاست_أفرو_يو_سيمبولس_تسلسل": "fastavro.io.symbols.Sequence",
    "فاست_أفرو_يو_سيمبولس_تيرمينال": "fastavro.io.symbols.Terminal",
    "فاست_أفرو_يو_سيمبولس_ثابت": "fastavro.io.symbols.Fixed",
    "فاست_أفرو_يو_سيمبولس_داوبل": "fastavro.io.symbols.Double",
    "فاست_أفرو_يو_سيمبولس_روت": "fastavro.io.symbols.Root",
    "فاست_أفرو_يو_سيمبولس_ريبيتير": "fastavro.io.symbols.Repeater",
    "فاست_أفرو_يو_سيمبولس_ريكورد_بدء": "fastavro.io.symbols.RecordStart",
    "فاست_أفرو_يو_سيمبولس_ريكورد_نهاية": "fastavro.io.symbols.RecordEnd",
    "فاست_أفرو_يو_سيمبولس_سيمبول": "fastavro.io.symbols.Symbol",
    "فاست_أفرو_يو_سيمبولس_سيمبول_جلب_افتراضي": "fastavro.io.symbols.Symbol.get_default",
    "فاست_أفرو_يو_سيمبولس_صحيح": "fastavro.io.symbols.Int",
    "فاست_أفرو_يو_سيمبولس_طبّق_بدء": "fastavro.io.symbols.MapStart",
    "فاست_أفرو_يو_سيمبولس_طبّق_مفتاح_ماركير": "fastavro.io.symbols.MapKeyMarker",
    "فاست_أفرو_يو_سيمبولس_طبّق_نهاية": "fastavro.io.symbols.MapEnd",
    "فاست_أفرو_يو_سيمبولس_عشري": "fastavro.io.symbols.Float",
    "فاست_أفرو_يو_سيمبولس_عنصر_نهاية": "fastavro.io.symbols.ItemEnd",
    "فاست_أفرو_يو_سيمبولس_فيلد_بدء": "fastavro.io.symbols.FieldStart",
    "فاست_أفرو_يو_سيمبولس_فيلد_نهاية": "fastavro.io.symbols.FieldEnd",
    "فاست_أفرو_يو_سيمبولس_لونج": "fastavro.io.symbols.Long",
    "فاست_أفرو_يو_سيمبولس_نص": "fastavro.io.symbols.String",
    "فاست_أفرو_يو_سيمبولس_نول": "fastavro.io.symbols.Null",
    "فاست_أفرو_يو_سيمبولس_ينوم": "fastavro.io.symbols.Enum",
    "فاست_أفرو_يو_سيمبولس_ينوم_لابيلس": "fastavro.io.symbols.EnumLabels",
}

FASTAVRO_CONSTS = {
    "فاست_أفرو_اقرأ_MAGIC": "fastavro.read.MAGIC",
    "فاست_أفرو_اقرأ_SYNC_SIZE": "fastavro.read.SYNC_SIZE",
    "فاست_أفرو_كونست_DAYS_SHIFT": "fastavro.const.DAYS_SHIFT",
    "فاست_أفرو_كونست_INT_MAX_VALUE": "fastavro.const.INT_MAX_VALUE",
    "فاست_أفرو_كونست_INT_MIN_VALUE": "fastavro.const.INT_MIN_VALUE",
    "فاست_أفرو_كونست_LONG_MAX_VALUE": "fastavro.const.LONG_MAX_VALUE",
    "فاست_أفرو_كونست_LONG_MIN_VALUE": "fastavro.const.LONG_MIN_VALUE",
    "فاست_أفرو_كونست_MCS_PER_HOUR": "fastavro.const.MCS_PER_HOUR",
    "فاست_أفرو_كونست_MCS_PER_ثانية": "fastavro.const.MCS_PER_SECOND",
    "فاست_أفرو_كونست_MCS_PER_دقيقة": "fastavro.const.MCS_PER_MINUTE",
    "فاست_أفرو_كونست_MLS_PER_HOUR": "fastavro.const.MLS_PER_HOUR",
    "فاست_أفرو_كونست_MLS_PER_ثانية": "fastavro.const.MLS_PER_SECOND",
    "فاست_أفرو_كونست_MLS_PER_دقيقة": "fastavro.const.MLS_PER_MINUTE",
    "فاست_أفرو_وتيلس_DAYS_SHIFT": "fastavro.utils.DAYS_SHIFT",
    "فاست_أفرو_وتيلس_INT_MAX_VALUE": "fastavro.utils.INT_MAX_VALUE",
    "فاست_أفرو_وتيلس_INT_MIN_VALUE": "fastavro.utils.INT_MIN_VALUE",
    "فاست_أفرو_وتيلس_LONG_MAX_VALUE": "fastavro.utils.LONG_MAX_VALUE",
    "فاست_أفرو_وتيلس_LONG_MIN_VALUE": "fastavro.utils.LONG_MIN_VALUE",
    "فاست_أفرو_وتيلس_MAX_تيميستامب_ميكروس": "fastavro.utils.MAX_TIMESTAMP_MICROS",
    "فاست_أفرو_وتيلس_MAX_تيميستامب_ميليس": "fastavro.utils.MAX_TIMESTAMP_MILLIS",
    "فاست_أفرو_وتيلس_MCS_PER_HOUR": "fastavro.utils.MCS_PER_HOUR",
    "فاست_أفرو_وتيلس_MLS_PER_HOUR": "fastavro.utils.MLS_PER_HOUR",
}

IMPORT_MODULES = ['fastavro', 'fastavro.const', 'fastavro.io.binary_decoder', 'fastavro.io.binary_encoder', 'fastavro.io.json_decoder', 'fastavro.io.json_encoder', 'fastavro.io.parser', 'fastavro.io.symbols', 'fastavro.json_read', 'fastavro.json_write', 'fastavro.read', 'fastavro.repository.base', 'fastavro.repository.flat_dict', 'fastavro.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fastavro)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAVRO_HELP = [
    "# fastavro - Avro سريع",
]

_FASTAVRO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastavro_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAVRO_CONSTS:
        return FASTAVRO_CONSTS[word]
    if word in FASTAVRO_FUNCS:
        return FASTAVRO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAVRO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAVRO_TOKEN.sub(_fastavro_replace, text)
