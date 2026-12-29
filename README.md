Last updated: 2026-12-07

# مكتبة py_runner_base للغة APL

مكتبة py_runner_base للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `py_runner_base`.

## التثبيت

```
عمار مكتبة تحميل py_runner_base
```

أو من داخل مشروعك:

```apl
استورد py_runner_base
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `py_runner_base`، فلازم تكون متسطبة:

```
pip install py-runner-base
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 28، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بي_رونير_أساس_رونير_أساس_رونير_أساس` | `py_runner_base.runner_base.RunnerBase` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_أضف_صحيح_ارج` | `py_runner_base.runner_base.RunnerBase.add_int_arg` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_أضف_عشري_ارج` | `py_runner_base.runner_base.RunnerBase.add_float_arg` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_أضف_كمد` | `py_runner_base.runner_base.RunnerBase.add_cmd` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_أضف_منطقي_ارج` | `py_runner_base.runner_base.RunnerBase.add_bool_arg` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_أضف_نص_ارج` | `py_runner_base.runner_base.RunnerBase.add_str_arg` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_احذف_كمد` | `py_runner_base.runner_base.RunnerBase.delete_cmd` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_جلب_كلي_معلومات` | `py_runner_base.runner_base.RunnerBase.get_cli_info` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_ريبورت_ير_مسج` | `py_runner_base.runner_base.RunnerBase.report_err_msg` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_ريجيستير` | `py_runner_base.runner_base.RunnerBase.register` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_شغّل_كل` | `py_runner_base.runner_base.RunnerBase.run_all` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_شغّل_كمد` | `py_runner_base.runner_base.RunnerBase.run_cmd` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_نوثينج_تشوسين` | `py_runner_base.runner_base.RunnerBase.nothing_chosen` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_هاندل_ونكنون_ارج` | `py_runner_base.runner_base.RunnerBase.handle_unknown_arg` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_هل_جيفين` | `py_runner_base.runner_base.RunnerBase.is_given` | دالة |
| `بي_رونير_أساس_رونير_أساس_رونير_أساس_ينيت_رونير_أساس` | `py_runner_base.runner_base.RunnerBase.init_runner_base` | دالة |
| `بي_رونير_أساس_سفك_سينجليتون_سيرفيسيس` | `py_runner_base.svc.SingletonServices` | دالة |
| `بي_رونير_أساس_سفك_سينجليتون_سيرفيسيس_ابورت` | `py_runner_base.svc.SingletonServices.abort` | دالة |
| `بي_رونير_أساس_كمد_طبّق_كمد_طبّق` | `py_runner_base.cmd_map.CmdMap` | دالة |
| `بي_رونير_أساس_كمد_طبّق_كمد_طبّق_أضف_كمد` | `py_runner_base.cmd_map.CmdMap.add_cmd` | دالة |
| `بي_رونير_أساس_كمد_طبّق_كمد_طبّق_برينت_هيلب` | `py_runner_base.cmd_map.CmdMap.print_help` | دالة |
| `بي_رونير_أساس_كمد_طبّق_كمد_طبّق_تشيك_فاليد_كمد` | `py_runner_base.cmd_map.CmdMap.check_valid_cmd` | دالة |
| `بي_رونير_أساس_كمد_طبّق_كمد_طبّق_جلب_بريريقس` | `py_runner_base.cmd_map.CmdMap.get_prereqs` | دالة |
| `بي_رونير_أساس_كمد_طبّق_كمد_طبّق_جلب_فن` | `py_runner_base.cmd_map.CmdMap.get_fn` | دالة |
| `بي_رونير_أساس_كمد_طبّق_كمد_طبّق_مرتب_كمدس` | `py_runner_base.cmd_map.CmdMap.sorted_cmds` | دالة |
| `بي_رونير_أساس_كمد_طبّق_كمد_طبّق_هل_ريجيستيريد` | `py_runner_base.cmd_map.CmdMap.is_registered` | دالة |
| `بي_رونير_أساس_كونستانتس_فيرسيون_كونستانتس_فيرسيون` | `py_runner_base.constants_version.ConstantsVersion` | دالة |
| `بي_رونير_أساس_كونستانتس_كونستانتس` | `py_runner_base.constants.Constants` | دالة |
