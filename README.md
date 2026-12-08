# مكتبة pytcspc للغة APL

مكتبة pytcspc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytcspc`.

## التثبيت

```
عمار مكتبة تحميل pytcspc
```

أو من داخل مشروعك:

```apl
استورد pytcspc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytcspc`، فلازم تكون متسطبة:

```
pip install pytcspc
```

## الكلمات اللي بتضيفها

**90 عنصراً عربياً** (الدوال: 89، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتكسبك_باتش_ابريف_كورد_بيانات` | `pytcspc.batch.abbrev_coord_data` | دالة |
| `بيتكسبك_باتش_افتح_زار_إلى_كسدس` | `pytcspc.batch.open_zarr_to_xds` | دالة |
| `بيتكسبك_باتش_افتح_زار_جمّع_إلى_كسدس` | `pytcspc.batch.open_zarr_group_to_xds` | دالة |
| `بيتكسبك_باتش_جلب_ينتينسيتي_يماجيس` | `pytcspc.batch.get_intensity_images` | دالة |
| `بيتكسبك_باتش_ريشاب_فور_بوس_تبت` | `pytcspc.batch.reshape_for_pos_tpt` | دالة |
| `بيتكسبك_باتش_زار_جراوبس` | `pytcspc.batch.zarr_groups` | دالة |
| `بيتكسبك_باتش_كونكات_زار_داتاسيتس` | `pytcspc.batch.concat_zarr_datasets` | دالة |
| `بيتكسبك_سبك_SPC` | `pytcspc.spc.SPC` | دالة |
| `بيتكسبك_سبك_SPC_جلب_فيليباث` | `pytcspc.spc.SPC.get_filepath` | دالة |
| `بيتكسبك_سبك_SPC_ديكي_كورف` | `pytcspc.spc.SPC.decay_curve` | دالة |
| `بيتكسبك_سبك_SPC_روي_فلي_تراجيكتوري` | `pytcspc.spc.SPC.roi_fli_trajectory` | دالة |
| `بيتكسبك_سبك_SPC_فيديو` | `pytcspc.spc.SPC.video` | دالة |
| `بيتكسبك_سبك_SPC_لينير_فهرس` | `pytcspc.spc.SPC.linear_index` | دالة |
| `بيتكسبك_سبك_SPC_نك_فيليوريت_نمط` | `pytcspc.spc.SPC.nc_filewrite_mode` | دالة |
| `بيتكسبك_سبك_SPC_يفينت_كورد_قائمة_فراميويس` | `pytcspc.spc.SPC.event_coord_list_framewise` | دالة |
| `بيتكسبك_سدت_اكق_فهرس_إلى_بوس_ت` | `pytcspc.sdt.acq_index_to_pos_t` | دالة |
| `بيتكسبك_سدت_باتش_كونفيرت_فليم_يماجيس` | `pytcspc.sdt.batch_convert_flim_images` | دالة |
| `بيتكسبك_سدت_به_اكويسيتيون_فهرس` | `pytcspc.sdt.bh_acquisition_index` | دالة |
| `بيتكسبك_سدت_جلب_اكقتيم` | `pytcspc.sdt.get_acqtime` | دالة |
| `بيتكسبك_سدت_حمّل_سدت` | `pytcspc.sdt.load_sdt` | دالة |
| `بيتكسبك_سدت_ديكي_كورف` | `pytcspc.sdt.decay_curve` | دالة |
| `بيتكسبك_سدت_سدت_كونفيرسيون_قائمة` | `pytcspc.sdt.sdt_conversion_list` | دالة |
| `بيتكسبك_سدت_كالكولات_متوسط_ليفيتيم_يماجيس` | `pytcspc.sdt.calculate_mean_lifetime_images` | دالة |
| `بيتكسبك_سدت_كوريكت_ينتينسيتي` | `pytcspc.sdt.correct_intensity` | دالة |
| `بيتكسبك_سدت_كونستروكت_مولتيتشانيل_فليم_يماج` | `pytcspc.sdt.construct_multichannel_flim_image` | دالة |
| `بيتكسبك_سدت_كونفيرت_سدتس` | `pytcspc.sdt.convert_sdts` | دالة |
| `بيتكسبك_سدت_متوسط_ليفيتيم_يماج` | `pytcspc.sdt.mean_lifetime_image` | دالة |
| `بيتكسبك_سدت_مجموع_يماجيس` | `pytcspc.sdt.sum_images` | دالة |
| `بيتكسبك_سدت_ينتينسيتي_يماج` | `pytcspc.sdt.intensity_image` | دالة |
| `بيتكسبك_سدتفيل_بايتات_2_نص` | `pytcspc.sdtfile.bytes2str` | دالة |
| `بيتكسبك_سدتفيل_بلوك_نو` | `pytcspc.sdtfile.BlockNo` | دالة |
| `بيتكسبك_سدتفيل_بلوك_نوع` | `pytcspc.sdtfile.BlockType` | دالة |
| `بيتكسبك_سدتفيل_سيتوب_بلوك` | `pytcspc.sdtfile.SetupBlock` | دالة |
| `بيتكسبك_سدتفيل_ملف_ريفيسيون` | `pytcspc.sdtfile.FileRevision` | دالة |
| `بيتكسبك_سدتفيل_ملف_معلومات` | `pytcspc.sdtfile.FileInfo` | دالة |
| `بيتكسبك_فكس_كالك_اكف` | `pytcspc.fcs.calc_acf` | دالة |
| `بيتكسبك_فليم_امبليتود_ديستريبوتيون` | `pytcspc.flim.amplitude_distribution` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع` | `pytcspc.flim.decay_group` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_بلوت` | `pytcspc.flim.decay_group.plot` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_بلوت_سامبليس` | `pytcspc.flim.decay_group.plot_samples` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_بوستيريور` | `pytcspc.flim.decay_group.posterior` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_جاك` | `pytcspc.flim.decay_group.jac` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_جلب_بارام_قيم` | `pytcspc.flim.decay_group.get_param_values` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_جلب_بارام_ليمس` | `pytcspc.flim.decay_group.get_param_lims` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_جيبس_عينة` | `pytcspc.flim.decay_group.gibbs_sample` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_حمّل_بيانات` | `pytcspc.flim.decay_group.load_data` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_راوموديل_إلى_فولموديل` | `pytcspc.flim.decay_group.rawmodel_to_fullmodel` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_ريسيدوال` | `pytcspc.flim.decay_group.residual` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_ريسيدوال_فيكسشيفت` | `pytcspc.flim.decay_group.residual_fixshift` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_سجل_ليكيليهود` | `pytcspc.flim.decay_group.log_likelihood` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_ضبط_بارام_سامبليس` | `pytcspc.flim.decay_group.set_param_samples` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_ضبط_بارام_قيم` | `pytcspc.flim.decay_group.set_param_values` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_ضبط_بارام_قيمة` | `pytcspc.flim.decay_group.set_param_value` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_فيت` | `pytcspc.flim.decay_group.fit` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_فيت_بارامس` | `pytcspc.flim.decay_group.fit_params` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_كوستوم_ليستسق` | `pytcspc.flim.decay_group.custom_leastsq` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_لم_ماتكس` | `pytcspc.flim.decay_group.lm_matx` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_موديل_1_يكسب` | `pytcspc.flim.decay_group.model_1exp` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_موديل_2_يكسب` | `pytcspc.flim.decay_group.model_2exp` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_موديل_3_يكسب` | `pytcspc.flim.decay_group.model_3exp` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_موديل_4_يكسب` | `pytcspc.flim.decay_group.model_4exp` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_موديل_بوليكسب` | `pytcspc.flim.decay_group.model_polyexp` | دالة |
| `بيتكسبك_فليم_ديكي_جمّع_يست_A` | `pytcspc.flim.decay_group.est_A` | دالة |
| `بيتكسبك_فليم_ريسامبل_فروم_هيست` | `pytcspc.flim.resample_from_hist` | دالة |
| `بيتكسبك_مولتيبليتاو_اوتوكوريلات` | `pytcspc.multipletau.autocorrelate` | دالة |
| `بيتكسبك_مولتيبليتاو_دتيب_وارنينج` | `pytcspc.multipletau.DtypeWarning` | دالة |
| `بيتكسبك_مولتيبليتاو_كوريلات` | `pytcspc.multipletau.correlate` | دالة |
| `بيتكسبك_مولتيبليتاو_كوريلات_نومبي` | `pytcspc.multipletau.correlate_numpy` | دالة |
| `بيتكسبك_مولتيبليتاو_ينفاليد_M_وارنينج` | `pytcspc.multipletau.InvalidMWarning` | دالة |
| `بيتكسبك_وتيل_بروجريس_باراليل` | `pytcspc.util.ProgressParallel` | دالة |
| `بيتكسبك_وتيل_برينت_ه_5` | `pytcspc.util.print_h5` | دالة |
| `بيتكسبك_وتيل_بلاتفورم_مسار` | `pytcspc.util.PlatformPath` | دالة |
| `بيتكسبك_وتيل_بيتس` | `pytcspc.util.bits` | دالة |
| `بيتكسبك_وتيل_تاريخ_ووقت_إلى_مينس` | `pytcspc.util.datetime_to_mins` | دالة |
| `بيتكسبك_وتيل_تديف_إلى_أدنى` | `pytcspc.util.tdiff_to_min` | دالة |
| `بيتكسبك_وتيل_ديرس_فنس_إلى_بروسيس` | `pytcspc.util.dirs_fns_to_process` | دالة |
| `بيتكسبك_وتيل_ريسامبل_يماج` | `pytcspc.util.resample_image` | دالة |
| `بيتكسبك_وتيل_ريوردير_قاموس` | `pytcspc.util.reorder_dict` | دالة |
| `بيتكسبك_وتيل_فرق_إلى_دقائق` | `pytcspc.util.delta_to_minutes` | دالة |
| `بيتكسبك_وتيل_فيليوريت_نمط` | `pytcspc.util.filewrite_mode` | دالة |
| `بيتكسبك_وتيل_قائمة_فيليس` | `pytcspc.util.list_files` | دالة |
| `بيتكسبك_وتيل_كاتيجوريكال_كولورماب` | `pytcspc.util.categorical_colormap` | دالة |
| `بيتكسبك_وتيل_كسدا_تشانجيداتاسيز` | `pytcspc.util.xda_changedatasize` | دالة |
| `بيتكسبك_وتيل_كولوربار` | `pytcspc.util.colorbar` | دالة |
| `بيتكسبك_وتيل_ه_5_إلى_قاموس` | `pytcspc.util.h5_to_dict` | دالة |
| `بيتكسبك_وتيل_ويثين_بيرسينتيل` | `pytcspc.util.within_percentile` | دالة |
| `بيتكسبك_وتيل_يحتوي_أي_تارجيتس` | `pytcspc.util.contains_any_targets` | دالة |
| `بيتكسبك_وتيل_يسنوتيبوك` | `pytcspc.util.isnotebook` | دالة |
| `بيتكسبك_وتيل_ينتينسيتي_كوريكتيون_ماسك` | `pytcspc.util.intensity_correction_mask` | دالة |
| `بيتكسبك_مولتيبليتاو_ZERO_كوتوف` | `pytcspc.multipletau.ZERO_CUTOFF` | ثابت |
