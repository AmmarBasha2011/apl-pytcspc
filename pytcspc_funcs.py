"""مولّد تلقائياً — مكتبة pytcspc لـ APL.

مكتبة pytcspc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytcspc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTCSPC_FUNCS = {
    "بيتكسبك_باتش_ابريف_كورد_بيانات": "pytcspc.batch.abbrev_coord_data",
    "بيتكسبك_باتش_افتح_زار_إلى_كسدس": "pytcspc.batch.open_zarr_to_xds",
    "بيتكسبك_باتش_افتح_زار_جمّع_إلى_كسدس": "pytcspc.batch.open_zarr_group_to_xds",
    "بيتكسبك_باتش_جلب_ينتينسيتي_يماجيس": "pytcspc.batch.get_intensity_images",
    "بيتكسبك_باتش_ريشاب_فور_بوس_تبت": "pytcspc.batch.reshape_for_pos_tpt",
    "بيتكسبك_باتش_زار_جراوبس": "pytcspc.batch.zarr_groups",
    "بيتكسبك_باتش_كونكات_زار_داتاسيتس": "pytcspc.batch.concat_zarr_datasets",
    "بيتكسبك_سبك_SPC": "pytcspc.spc.SPC",
    "بيتكسبك_سبك_SPC_جلب_فيليباث": "pytcspc.spc.SPC.get_filepath",
    "بيتكسبك_سبك_SPC_ديكي_كورف": "pytcspc.spc.SPC.decay_curve",
    "بيتكسبك_سبك_SPC_روي_فلي_تراجيكتوري": "pytcspc.spc.SPC.roi_fli_trajectory",
    "بيتكسبك_سبك_SPC_فيديو": "pytcspc.spc.SPC.video",
    "بيتكسبك_سبك_SPC_لينير_فهرس": "pytcspc.spc.SPC.linear_index",
    "بيتكسبك_سبك_SPC_نك_فيليوريت_نمط": "pytcspc.spc.SPC.nc_filewrite_mode",
    "بيتكسبك_سبك_SPC_يفينت_كورد_قائمة_فراميويس": "pytcspc.spc.SPC.event_coord_list_framewise",
    "بيتكسبك_سدت_اكق_فهرس_إلى_بوس_ت": "pytcspc.sdt.acq_index_to_pos_t",
    "بيتكسبك_سدت_باتش_كونفيرت_فليم_يماجيس": "pytcspc.sdt.batch_convert_flim_images",
    "بيتكسبك_سدت_به_اكويسيتيون_فهرس": "pytcspc.sdt.bh_acquisition_index",
    "بيتكسبك_سدت_جلب_اكقتيم": "pytcspc.sdt.get_acqtime",
    "بيتكسبك_سدت_حمّل_سدت": "pytcspc.sdt.load_sdt",
    "بيتكسبك_سدت_ديكي_كورف": "pytcspc.sdt.decay_curve",
    "بيتكسبك_سدت_سدت_كونفيرسيون_قائمة": "pytcspc.sdt.sdt_conversion_list",
    "بيتكسبك_سدت_كالكولات_متوسط_ليفيتيم_يماجيس": "pytcspc.sdt.calculate_mean_lifetime_images",
    "بيتكسبك_سدت_كوريكت_ينتينسيتي": "pytcspc.sdt.correct_intensity",
    "بيتكسبك_سدت_كونستروكت_مولتيتشانيل_فليم_يماج": "pytcspc.sdt.construct_multichannel_flim_image",
    "بيتكسبك_سدت_كونفيرت_سدتس": "pytcspc.sdt.convert_sdts",
    "بيتكسبك_سدت_متوسط_ليفيتيم_يماج": "pytcspc.sdt.mean_lifetime_image",
    "بيتكسبك_سدت_مجموع_يماجيس": "pytcspc.sdt.sum_images",
    "بيتكسبك_سدت_ينتينسيتي_يماج": "pytcspc.sdt.intensity_image",
    "بيتكسبك_سدتفيل_بايتات_2_نص": "pytcspc.sdtfile.bytes2str",
    "بيتكسبك_سدتفيل_بلوك_نو": "pytcspc.sdtfile.BlockNo",
    "بيتكسبك_سدتفيل_بلوك_نوع": "pytcspc.sdtfile.BlockType",
    "بيتكسبك_سدتفيل_سيتوب_بلوك": "pytcspc.sdtfile.SetupBlock",
    "بيتكسبك_سدتفيل_ملف_ريفيسيون": "pytcspc.sdtfile.FileRevision",
    "بيتكسبك_سدتفيل_ملف_معلومات": "pytcspc.sdtfile.FileInfo",
    "بيتكسبك_فكس_كالك_اكف": "pytcspc.fcs.calc_acf",
    "بيتكسبك_فليم_امبليتود_ديستريبوتيون": "pytcspc.flim.amplitude_distribution",
    "بيتكسبك_فليم_ديكي_جمّع": "pytcspc.flim.decay_group",
    "بيتكسبك_فليم_ديكي_جمّع_بلوت": "pytcspc.flim.decay_group.plot",
    "بيتكسبك_فليم_ديكي_جمّع_بلوت_سامبليس": "pytcspc.flim.decay_group.plot_samples",
    "بيتكسبك_فليم_ديكي_جمّع_بوستيريور": "pytcspc.flim.decay_group.posterior",
    "بيتكسبك_فليم_ديكي_جمّع_جاك": "pytcspc.flim.decay_group.jac",
    "بيتكسبك_فليم_ديكي_جمّع_جلب_بارام_قيم": "pytcspc.flim.decay_group.get_param_values",
    "بيتكسبك_فليم_ديكي_جمّع_جلب_بارام_ليمس": "pytcspc.flim.decay_group.get_param_lims",
    "بيتكسبك_فليم_ديكي_جمّع_جيبس_عينة": "pytcspc.flim.decay_group.gibbs_sample",
    "بيتكسبك_فليم_ديكي_جمّع_حمّل_بيانات": "pytcspc.flim.decay_group.load_data",
    "بيتكسبك_فليم_ديكي_جمّع_راوموديل_إلى_فولموديل": "pytcspc.flim.decay_group.rawmodel_to_fullmodel",
    "بيتكسبك_فليم_ديكي_جمّع_ريسيدوال": "pytcspc.flim.decay_group.residual",
    "بيتكسبك_فليم_ديكي_جمّع_ريسيدوال_فيكسشيفت": "pytcspc.flim.decay_group.residual_fixshift",
    "بيتكسبك_فليم_ديكي_جمّع_سجل_ليكيليهود": "pytcspc.flim.decay_group.log_likelihood",
    "بيتكسبك_فليم_ديكي_جمّع_ضبط_بارام_سامبليس": "pytcspc.flim.decay_group.set_param_samples",
    "بيتكسبك_فليم_ديكي_جمّع_ضبط_بارام_قيم": "pytcspc.flim.decay_group.set_param_values",
    "بيتكسبك_فليم_ديكي_جمّع_ضبط_بارام_قيمة": "pytcspc.flim.decay_group.set_param_value",
    "بيتكسبك_فليم_ديكي_جمّع_فيت": "pytcspc.flim.decay_group.fit",
    "بيتكسبك_فليم_ديكي_جمّع_فيت_بارامس": "pytcspc.flim.decay_group.fit_params",
    "بيتكسبك_فليم_ديكي_جمّع_كوستوم_ليستسق": "pytcspc.flim.decay_group.custom_leastsq",
    "بيتكسبك_فليم_ديكي_جمّع_لم_ماتكس": "pytcspc.flim.decay_group.lm_matx",
    "بيتكسبك_فليم_ديكي_جمّع_موديل_1_يكسب": "pytcspc.flim.decay_group.model_1exp",
    "بيتكسبك_فليم_ديكي_جمّع_موديل_2_يكسب": "pytcspc.flim.decay_group.model_2exp",
    "بيتكسبك_فليم_ديكي_جمّع_موديل_3_يكسب": "pytcspc.flim.decay_group.model_3exp",
    "بيتكسبك_فليم_ديكي_جمّع_موديل_4_يكسب": "pytcspc.flim.decay_group.model_4exp",
    "بيتكسبك_فليم_ديكي_جمّع_موديل_بوليكسب": "pytcspc.flim.decay_group.model_polyexp",
    "بيتكسبك_فليم_ديكي_جمّع_يست_A": "pytcspc.flim.decay_group.est_A",
    "بيتكسبك_فليم_ريسامبل_فروم_هيست": "pytcspc.flim.resample_from_hist",
    "بيتكسبك_مولتيبليتاو_اوتوكوريلات": "pytcspc.multipletau.autocorrelate",
    "بيتكسبك_مولتيبليتاو_دتيب_وارنينج": "pytcspc.multipletau.DtypeWarning",
    "بيتكسبك_مولتيبليتاو_كوريلات": "pytcspc.multipletau.correlate",
    "بيتكسبك_مولتيبليتاو_كوريلات_نومبي": "pytcspc.multipletau.correlate_numpy",
    "بيتكسبك_مولتيبليتاو_ينفاليد_M_وارنينج": "pytcspc.multipletau.InvalidMWarning",
    "بيتكسبك_وتيل_بروجريس_باراليل": "pytcspc.util.ProgressParallel",
    "بيتكسبك_وتيل_برينت_ه_5": "pytcspc.util.print_h5",
    "بيتكسبك_وتيل_بلاتفورم_مسار": "pytcspc.util.PlatformPath",
    "بيتكسبك_وتيل_بيتس": "pytcspc.util.bits",
    "بيتكسبك_وتيل_تاريخ_ووقت_إلى_مينس": "pytcspc.util.datetime_to_mins",
    "بيتكسبك_وتيل_تديف_إلى_أدنى": "pytcspc.util.tdiff_to_min",
    "بيتكسبك_وتيل_ديرس_فنس_إلى_بروسيس": "pytcspc.util.dirs_fns_to_process",
    "بيتكسبك_وتيل_ريسامبل_يماج": "pytcspc.util.resample_image",
    "بيتكسبك_وتيل_ريوردير_قاموس": "pytcspc.util.reorder_dict",
    "بيتكسبك_وتيل_فرق_إلى_دقائق": "pytcspc.util.delta_to_minutes",
    "بيتكسبك_وتيل_فيليوريت_نمط": "pytcspc.util.filewrite_mode",
    "بيتكسبك_وتيل_قائمة_فيليس": "pytcspc.util.list_files",
    "بيتكسبك_وتيل_كاتيجوريكال_كولورماب": "pytcspc.util.categorical_colormap",
    "بيتكسبك_وتيل_كسدا_تشانجيداتاسيز": "pytcspc.util.xda_changedatasize",
    "بيتكسبك_وتيل_كولوربار": "pytcspc.util.colorbar",
    "بيتكسبك_وتيل_ه_5_إلى_قاموس": "pytcspc.util.h5_to_dict",
    "بيتكسبك_وتيل_ويثين_بيرسينتيل": "pytcspc.util.within_percentile",
    "بيتكسبك_وتيل_يحتوي_أي_تارجيتس": "pytcspc.util.contains_any_targets",
    "بيتكسبك_وتيل_يسنوتيبوك": "pytcspc.util.isnotebook",
    "بيتكسبك_وتيل_ينتينسيتي_كوريكتيون_ماسك": "pytcspc.util.intensity_correction_mask",
}

PYTCSPC_CONSTS = {
    "بيتكسبك_مولتيبليتاو_ZERO_كوتوف": "pytcspc.multipletau.ZERO_CUTOFF",
}

IMPORT_MODULES = ['pytcspc', 'pytcspc.batch', 'pytcspc.fcs', 'pytcspc.flim', 'pytcspc.multipletau', 'pytcspc.sdt', 'pytcspc.sdtfile', 'pytcspc.spc', 'pytcspc.util']
IMPORT_CHECK = r"(?<![\w.])(?:pytcspc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTCSPC_HELP = [
    "# pytcspc - مكتبة pytcspc للغة APL",
]

_PYTCSPC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytcspc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTCSPC_CONSTS:
        return PYTCSPC_CONSTS[word]
    if word in PYTCSPC_FUNCS:
        return PYTCSPC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTCSPC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTCSPC_TOKEN.sub(_pytcspc_replace, text)
