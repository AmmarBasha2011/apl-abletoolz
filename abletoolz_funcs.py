"""مولّد تلقائياً — مكتبة abletoolz لـ APL.

مكتبة abletoolz للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية abletoolz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ABLETOOLZ_FUNCS = {
    "ابليتولز_ابليتون_تراك_ابليتون_تراك": "abletoolz.ableton_track.AbletonTrack",
    "ابليتولز_ابليتون_تراك_ابليتون_تراك_كليب_ارانجيمينت_كولورس": "abletoolz.ableton_track.AbletonTrack.clip_arangement_colors",
    "ابليتولز_ابليتون_تراك_ابليتون_تراك_كليب_كليبفيو_كولورس": "abletoolz.ableton_track.AbletonTrack.clip_clipview_colors",
    "ابليتولز_ابليتون_تراك_ابليتون_تراك_كليبس_ارانجيمينت": "abletoolz.ableton_track.AbletonTrack.clips_arrangement",
    "ابليتولز_ابليتون_تراك_ابليتون_تراك_كليبس_كليبفيو": "abletoolz.ableton_track.AbletonTrack.clips_clipview",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط": "abletoolz.ableton_set.AbletonSet",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_افتح_فولدير": "abletoolz.ableton_set.AbletonSet.open_folder",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_اكتب_ضبط": "abletoolz.ableton_set.AbletonSet.write_set",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_بارس": "abletoolz.ableton_set.AbletonSet.parse",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_بارس_فست_يليمينت": "abletoolz.ableton_set.AbletonSet.parse_vst_element",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_برينت_تراكس": "abletoolz.ableton_set.AbletonSet.print_tracks",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_بلوجين_بوفيرس": "abletoolz.ableton_set.AbletonSet.plugin_buffers",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_جد_بروجيكت_روت_فولدير": "abletoolz.ableton_set.AbletonSet.find_project_root_folder",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_جد_فورثيست_بار": "abletoolz.ableton_set.AbletonSet.find_furthest_bar",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_جرادينت_تراكس": "abletoolz.ableton_set.AbletonSet.gradient_tracks",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_جلب_بم": "abletoolz.ableton_set.AbletonSet.get_bpm",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_جلب_ملف_تيميس": "abletoolz.ableton_set.AbletonSet.get_file_times",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_جينيرات_كسمل": "abletoolz.ableton_set.AbletonSet.generate_xml",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_حمّل_تراكس": "abletoolz.ableton_set.AbletonSet.load_tracks",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_حمّل_فيرسيون": "abletoolz.ableton_set.AbletonSet.load_version",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_ريستور_ملف_تيميس": "abletoolz.ableton_set.AbletonSet.restore_file_times",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_ساف_ضبط": "abletoolz.ableton_set.AbletonSet.save_set",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_ساف_كسمل": "abletoolz.ableton_set.AbletonSet.save_xml",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_سيرتش_بلوجينس": "abletoolz.ableton_set.AbletonSet.search_plugins",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_ضبط_اوديو_اوتبوت": "abletoolz.ableton_set.AbletonSet.set_audio_output",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_ضبط_تراك_هيغتس": "abletoolz.ableton_set.AbletonSet.set_track_heights",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_ضبط_تراك_ويدثس": "abletoolz.ableton_set.AbletonSet.set_track_widths",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_عينة_ريسولتس": "abletoolz.ableton_set.AbletonSet.sample_results",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_فولد_تراكس": "abletoolz.ableton_set.AbletonSet.fold_tracks",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_فيكس_سامبليس": "abletoolz.ableton_set.AbletonSet.fix_samples",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_قائمة_بلوجينس": "abletoolz.ableton_set.AbletonSet.list_plugins",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_قائمة_سامبليس": "abletoolz.ableton_set.AbletonSet.list_samples",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_مسار_سيباراتور_نوع": "abletoolz.ableton_set.AbletonSet.path_separator_type",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_ونفولد_تراكس": "abletoolz.ableton_set.AbletonSet.unfold_tracks",
    "ابليتولز_ابليتون_ضبط_ابليتون_ضبط_يستيمات_طول": "abletoolz.ableton_set.AbletonSet.estimate_length",
    "ابليتولز_ابليتون_ضبط_ابوف_فيرسيون": "abletoolz.ableton_set.above_version",
    "ابليتولز_ابليتون_ضبط_ضبط_خطأ": "abletoolz.ableton_set.SetError",
    "ابليتولز_ابليتون_ضبط_ضبط_لوديد": "abletoolz.ableton_set.set_loaded",
    "ابليتولز_ابليتون_ضبط_ضبط_وبيراتينج_سيستيم": "abletoolz.ableton_set.SetOperatingSystem",
    "ابليتولز_ابليتون_ضبط_فيرسيون_سوبورتيد": "abletoolz.ableton_set.version_supported",
    "ابليتولز_ابليتون_ضبط_يليمينتس_يكوال": "abletoolz.ableton_set.elements_equal",
    "ابليتولز_ديكود_ينكود_بارس_خطأ": "abletoolz.decode_encode.ParseError",
    "ابليتولز_ديكود_ينكود_كسمل_إلى_نص": "abletoolz.decode_encode.xml_to_string",
    "ابليتولز_ديكود_ينكود_نص_إلى_كسمل": "abletoolz.decode_encode.string_to_xml",
    "ابليتولز_ديكود_ينكود_نص_إلى_هيكس": "abletoolz.decode_encode.string_to_hex",
    "ابليتولز_ديكود_ينكود_هيكس_إلى_نص": "abletoolz.decode_encode.hex_to_string",
    "ابليتولز_عينة_داتاباسير_إنشاء_دب_إنشاء_ور_حدّث_دب": "abletoolz.sample_databaser.create_db.create_or_update_db",
    "ابليتولز_عينة_داتاباسير_إنشاء_دب_جلب_كل_اوديو_فيليس": "abletoolz.sample_databaser.create_db.get_all_audio_files",
    "ابليتولز_عينة_داتاباسير_إنشاء_دب_حمّل_دب": "abletoolz.sample_databaser.create_db.load_db",
    "ابليتولز_كلي_بارس_ارجومينتس": "abletoolz.cli.parse_arguments",
    "ابليتولز_كلي_بروسيس": "abletoolz.cli.process",
    "ابليتولز_كلي_بروسيس_ضبط": "abletoolz.cli.process_set",
    "ابليتولز_كلي_جلب_باثليب_وبجيكتس": "abletoolz.cli.get_pathlib_objects",
    "ابليتولز_كلي_مين": "abletoolz.cli.main",
    "ابليتولز_كلي_هل_فاليد_دير_مسار": "abletoolz.cli.is_valid_dir_path",
    "ابليتولز_كولور_تولس_إنشاء_جرادينت": "abletoolz.color_tools.create_gradient",
    "ابليتولز_كولور_تولس_إنشاء_جرادينت_ابليتون": "abletoolz.color_tools.create_gradient_ableton",
    "ابليتولز_كولور_تولس_إنشاء_جرادينت_فروم_باليت_سيد_2000": "abletoolz.color_tools.create_gradient_from_palette_ciede2000",
    "ابليتولز_كولور_تولس_جد_فورثيست_كولور_سيد_2000": "abletoolz.color_tools.find_furthest_color_ciede2000",
    "ابليتولز_كولور_تولس_جد_كلوسيست_كولور_سيد_2000": "abletoolz.color_tools.find_closest_color_ciede2000",
    "ابليتولز_كولور_تولس_رتّب_كولورس_سيد_2000": "abletoolz.color_tools.sort_colors_ciede2000",
    "ابليتولز_كولور_تولس_رجب_إلى_هيكس": "abletoolz.color_tools.rgb_to_hex",
    "ابليتولز_كولور_تولس_كوستوم_فرق_ي_سي_2000": "abletoolz.color_tools.custom_delta_e_cie2000",
    "ابليتولز_كولور_تولس_هيكس_إلى_رجب": "abletoolz.color_tools.hex_to_rgb",
    "ابليتولز_كولور_تولس_هيكس_إلى_لاب_كولور": "abletoolz.color_tools.hex_to_lab_color",
    "ابليتولز_كولور_تولس_ينتيربولات_كولور": "abletoolz.color_tools.interpolate_color",
    "ابليتولز_ميسك_ابليتولز_خطأ": "abletoolz.misc.AbletoolzError",
    "ابليتولز_ميسك_جلب_يليمينت": "abletoolz.misc.get_element",
    "ابليتولز_ميسك_نوت_ترانسلاتور": "abletoolz.misc.note_translator",
    "ابليتولز_ميسك_يليمينت_نوت_فاوند": "abletoolz.misc.ElementNotFound",
    "ابليتولز_وتيلس_إنشاء_باكوب": "abletoolz.utils.create_backup",
    "ابليتولز_وتيلس_بارس_ماك_بيانات": "abletoolz.utils.parse_mac_data",
    "ابليتولز_وتيلس_بارس_نوافذ_بيانات": "abletoolz.utils.parse_windows_data",
    "ابليتولز_وتيلس_بارس_هيكس_مسار": "abletoolz.utils.parse_hex_path",
    "ابليتولز_وتيلس_تشيك_ريلاتيف_مسار": "abletoolz.utils.check_relative_path",
    "ابليتولز_وتيلس_جلب_عينة_حجم": "abletoolz.utils.get_sample_size",
    "ابليتولز_وتيلس_عينة_ريف": "abletoolz.utils.SampleRef",
    "ابليتولز_وتيلس_عينة_ريف_امسح_سيرتش_هينتس": "abletoolz.utils.SampleRef.clear_search_hints",
    "ابليتولز_وتيلس_عينة_ريف_جلب_ريلاتيف_قيمة": "abletoolz.utils.SampleRef.get_relative_value",
    "ابليتولز_وتيلس_عينة_ريف_جلب_ريلاتيف_نوع": "abletoolz.utils.SampleRef.get_relative_type",
    "ابليتولز_وتيلس_عينة_ريف_جلب_وريجينال_ملف_ريف": "abletoolz.utils.SampleRef.get_original_file_ref",
    "ابليتولز_وتيلس_عينة_ريف_ضبط_ابسولوت": "abletoolz.utils.SampleRef.set_absolute",
    "ابليتولز_وتيلس_عينة_ريف_ضبط_ريلاتيف": "abletoolz.utils.SampleRef.set_relative",
    "ابليتولز_وتيلس_عينة_ريف_ضبط_ريلاتيف_نوع": "abletoolz.utils.SampleRef.set_relative_type",
    "ابليتولز_وتيلس_عينة_ريف_فروم_يليمينت": "abletoolz.utils.SampleRef.from_element",
    "ابليتولز_وتيلس_فورمات_تاريخ": "abletoolz.utils.format_date",
    "ابليتولز_وتيلس_مسار_سيباراتور_نوع": "abletoolz.utils.path_separator_type",
}

ABLETOOLZ_CONSTS = {
    "ابليتولز_ابليتون_تراك_B": "abletoolz.ableton_track.B",
    "ابليتولز_ابليتون_تراك_C": "abletoolz.ableton_track.C",
    "ابليتولز_ابليتون_تراك_G": "abletoolz.ableton_track.G",
    "ابليتولز_ابليتون_تراك_M": "abletoolz.ableton_track.M",
    "ابليتولز_ابليتون_ضبط_B": "abletoolz.ableton_set.B",
    "ابليتولز_ابليتون_ضبط_C": "abletoolz.ableton_set.C",
    "ابليتولز_ابليتون_ضبط_CB": "abletoolz.ableton_set.CB",
    "ابليتولز_ابليتون_ضبط_G": "abletoolz.ableton_set.G",
    "ابليتولز_ابليتون_ضبط_M": "abletoolz.ableton_set.M",
    "ابليتولز_ابليتون_ضبط_R": "abletoolz.ableton_set.R",
    "ابليتولز_ابليتون_ضبط_RB": "abletoolz.ableton_set.RB",
    "ابليتولز_ابليتون_ضبط_RST": "abletoolz.ableton_set.RST",
    "ابليتولز_ابليتون_ضبط_Y": "abletoolz.ableton_set.Y",
    "ابليتولز_كلي_B": "abletoolz.cli.B",
    "ابليتولز_كلي_C": "abletoolz.cli.C",
    "ابليتولز_كلي_CB": "abletoolz.cli.CB",
    "ابليتولز_كلي_M": "abletoolz.cli.M",
    "ابليتولز_كلي_R": "abletoolz.cli.R",
    "ابليتولز_كلي_Y": "abletoolz.cli.Y",
    "ابليتولز_كلي_باكوب_DIR": "abletoolz.cli.BACKUP_DIR",
    "ابليتولز_ميسك_B": "abletoolz.misc.B",
    "ابليتولز_ميسك_BB": "abletoolz.misc.BB",
    "ابليتولز_ميسك_BOLD": "abletoolz.misc.BOLD",
    "ابليتولز_ميسك_C": "abletoolz.misc.C",
    "ابليتولز_ميسك_CB": "abletoolz.misc.CB",
    "ابليتولز_ميسك_G": "abletoolz.misc.G",
    "ابليتولز_ميسك_GB": "abletoolz.misc.GB",
    "ابليتولز_ميسك_M": "abletoolz.misc.M",
    "ابليتولز_ميسك_MB": "abletoolz.misc.MB",
    "ابليتولز_ميسك_R": "abletoolz.misc.R",
    "ابليتولز_ميسك_RB": "abletoolz.misc.RB",
    "ابليتولز_ميسك_RST": "abletoolz.misc.RST",
    "ابليتولز_ميسك_Y": "abletoolz.misc.Y",
    "ابليتولز_ميسك_YB": "abletoolz.misc.YB",
    "ابليتولز_ميسك_باكوب_DIR": "abletoolz.misc.BACKUP_DIR",
    "ابليتولز_وتيلس_B": "abletoolz.utils.B",
    "ابليتولز_وتيلس_R": "abletoolz.utils.R",
    "ابليتولز_وتيلس_Y": "abletoolz.utils.Y",
    "ابليتولز_وتيلس_باكوب_DIR": "abletoolz.utils.BACKUP_DIR",
}

IMPORT_MODULES = ['abletoolz', 'abletoolz.ableton_set', 'abletoolz.ableton_track', 'abletoolz.cli', 'abletoolz.color_tools', 'abletoolz.decode_encode', 'abletoolz.misc', 'abletoolz.sample_databaser.create_db', 'abletoolz.utils']
IMPORT_CHECK = r"(?<![\w.])(?:abletoolz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ABLETOOLZ_HELP = [
    "# abletoolz - مكتبة abletoolz للغة APL",
]

_ABLETOOLZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _abletoolz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ABLETOOLZ_CONSTS:
        return ABLETOOLZ_CONSTS[word]
    if word in ABLETOOLZ_FUNCS:
        return ABLETOOLZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ABLETOOLZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ABLETOOLZ_TOKEN.sub(_abletoolz_replace, text)
