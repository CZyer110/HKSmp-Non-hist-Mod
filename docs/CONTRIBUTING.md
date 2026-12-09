# Как обновлять документацию

[К оглавлению](README.md) · [Редактировать на GitHub](https://github.com/CZyer110/HKSmp-Non-hist-Mod/edit/main/docs/CONTRIBUTING.md)

1. Откройте нужную страницу и нажмите «Редактировать на GitHub».
2. Исправьте текст или значение.
3. Сохраните правку. Если GitHub предложит создать ветку, откройте pull request.

Числовые таблицы пока сверяются и обновляются вручную. При правке значения укажите сборку и источник. Русский и английский тексты используют одну таблицу.

<details>
<summary>Для ответственного за числовую таблицу</summary>

### Формат записи

| Объект | Ваниль → GitHub `main` | Steam Workshop | Условие и эффект | Источник и проверка |
| --- | --- | --- | --- | --- |
| «Урбанизация» (`FRA_metropolitan_france`) | 70 → 35 дней (HOI4 1.20.1 → `309924c`) | 70 дней (2.5.1, манифест `1400691727952715549`) | Французское дерево. Сокращается срок выполнения фокуса | Длительность сверена в интерфейсе трёх сборок. [Файл мода](https://github.com/CZyer110/HKSmp-Non-hist-Mod/blob/309924c20c8ea0b89d496f97c585c95cc4ac3567/HKSMPmod%28nonHIST%29/common/national_focus/france.txt#L170-L184) |

Указывайте единицы и условия применения. Для нового объекта без ванильного аналога ставьте отметку «новое» в статье.

### Повторная сверка по локальному аудиту

Для редакторских правок достаточно GitHub. Чтобы перепроверить цифры, запустите `tools/audit.py` из сохранённого пакета `HKS_NonHist_Documentation` на компьютере с установленной игрой. Укажите актуальные пути и сведения о базовой игре.

```powershell
$audit = 'D:\audit\HKS_NonHist_Documentation'
$repo = 'D:\audit\HKSmp-Non-hist-Mod'
$game = 'D:\SteamLibrary\steamapps\common\Hearts of Iron IV'
$workshop = 'D:\SteamLibrary\steamapps\workshop\content\394360\3536010404'
$out = Join-Path $env:TEMP 'HKS-non-hist-audit-next'

py -3.12 -X utf8 -B (Join-Path $audit 'tools\audit.py') `
  --vanilla $game --vanilla-version '1.20.1.0.0fd1 (724a), Steam build 26921304' `
  --mod $repo --mod-registry-descriptor (Join-Path $repo 'HKSMPmod(nonHIST).mod') `
  --workshop $workshop --prior-freshness (Join-Path $audit 'data\freshness.json') `
  --out $out
```

Для сопоставления тех же входных данных повторите параметры прошлого прогона, включая `--previous` и `--previous-commit`, если они применялись. `freshness.json` показывает, сменились ли входы. Сверьте строки из `changes.json` с игровыми файлами и вручную обновите [числовой CSV](balance-numbers.csv) и затронутые статьи. `workshop_object_differences.csv` укажет объекты, которые нужно проверить отдельно в Workshop. Вывод анализатора хранится в `--out`. Пояснения в `docs/` редактируются отдельно.

Чтобы отслеживать отдельное ручное пояснение, передайте `--annotations <путь к JSON>`. Каждая запись массива `entries` содержит `id`, `mod_hash` и `vanilla_hash` из `changes.json`, путь к статье в `document` и пояснение в `comment`. Если одной стороны сравнения нет, используйте `null` в соответствующем поле хеша. В `annotation_freshness.csv` статус `outdated` предлагает перепроверить пояснение, а `missing` означает, что исходная строка исчезла из сравнения.

</details>
