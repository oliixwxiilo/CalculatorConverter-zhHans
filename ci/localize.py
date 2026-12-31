#!/usr/bin/env python3
"""Apply Simplified Chinese UI localization to upstream CalculatorConverter."""
from pathlib import Path
import plistlib

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "upstream"

# Unit title translations. Keys follow Apple's Calculate framework unit identifiers.
UNIT = {
    "meter":"米","kilometer":"千米","centimeter":"厘米","millimeter":"毫米","micrometer":"微米","nanometer":"纳米",
    "mile":"英里","yard":"码","foot":"英尺","inch":"英寸","nautical mile":"海里",
    "square meter":"平方米","square kilometer":"平方千米","square centimeter":"平方厘米","square millimeter":"平方毫米",
    "square mile":"平方英里","square yard":"平方码","square foot":"平方英尺","square inch":"平方英寸","hectare":"公顷","acre":"英亩","are":"公亩",
    "cubic meter":"立方米","cubic centimeter":"立方厘米","cubic foot":"立方英尺","liter":"升","milliliter":"毫升","centiliter":"厘升",
    "gallon":"加仑","US gallon":"美制加仑","UK gallon":"英制加仑","quart":"夸脱","US quart":"美制夸脱","UK quart":"英制夸脱",
    "pint":"品脱","US pint":"美制品脱","UK pint":"英制品脱","cup":"杯","fluid ounce":"液量盎司","US fluid ounce":"美制液量盎司","UK fluid ounce":"英制液量盎司",
    "teaspoon":"茶匙","tablespoon":"汤匙",
    "kilogram":"千克","gram":"克","milligram":"毫克","microgram":"微克","metric ton":"公吨","tonne":"公吨","pound":"磅","ounce":"盎司","stone":"英石",
    "newton":"牛顿","pound-force":"磅力","kilogram-force":"千克力","slug":"斯勒格",
    "meter per second":"米/秒","kilometer per hour":"千米/小时","mile per hour":"英里/小时","foot per second":"英尺/秒","knot":"节",
    "celsius":"摄氏度","fahrenheit":"华氏度","kelvin":"开尔文",
    "second":"秒","millisecond":"毫秒","microsecond":"微秒","nanosecond":"纳秒","minute":"分钟","hour":"小时","day":"天","week":"周","year":"年","light year":"光年",
    "byte":"字节","bit":"比特","kilobyte":"千字节","megabyte":"兆字节","gigabyte":"吉字节","terabyte":"太字节","petabyte":"拍字节",
    "kibibyte":"KiB","mebibyte":"MiB","gibibyte":"GiB","tebibyte":"TiB","pebibyte":"PiB",
    "joule":"焦耳","kilojoule":"千焦","calorie":"卡路里","kilocalorie":"千卡","watt":"瓦","kilowatt":"千瓦","kilowatt hour":"千瓦时",
    "pascal":"帕斯卡","kilopascal":"千帕","bar":"巴","atmosphere":"标准大气压","torr":"托","inch of mercury":"英寸汞柱","pound per square inch":"磅/平方英寸",
    "radian":"弧度","degree":"度","arcsecond":"角秒","arcminute":"角分","milliradian":"毫弧度","microradian":"微弧度",
    "liter per 100 kilometers":"升/百千米","gallon per 100 miles":"加仑/百英里","mile per gallon":"英里/加仑",
    "British thermal unit":"英热单位","erg":"尔格","dyne":"达因","newton meter":"牛顿米","parsec":"秒差距",
    "microarcsecond":"微角秒","Microarcsecond":"微角秒","milliarcsecond":"毫角秒","Milliarcsecond":"毫角秒",
    "poundal":"磅达因","Poundal":"磅达因","kilometer per liter":"千米/升","Kilometer per Liter":"千米/升",
    "fluid dram":"液量打兰","Fluid Dram":"液量打兰","BTU per minute":"英热单位/分钟","BTU per Minute":"英热单位/分钟",
    "horsepower":"马力","Horsepower":"马力","pascal":"帕斯卡","Pascal":"帕斯卡",
    "pound per square inch":"磅/平方英寸","Pound per Square Inch":"磅/平方英寸",
    "foot pound":"英尺磅","Foot Pound":"英尺磅","dram":"打兰","Dram":"打兰",
    "long ton":"长吨","Long Ton":"长吨","metric ton":"公吨","Metric Ton":"公吨",
    "short ton":"短吨","Short Ton":"短吨","astronomical unit":"天文单位","Astronomical Unit":"天文单位",
    "decimeter":"分米","Decimeter":"分米","decare":"达卡尔","Decare":"达卡尔",
    "stremma":"斯特雷马","Stremma":"斯特雷马",
    "Torr":"托","PSI":"磅/平方英寸","HP":"马力","metric tonne":"公吨","british thermal unit":"英热单位",
    "kibibyte":"千比字节","Kibibyte":"千比字节","mebibyte":"兆比字节","Mebibyte":"兆比字节",
    "gibibyte":"吉比字节","Gibibyte":"吉比字节","tebibyte":"太比字节","Tebibyte":"太比字节",
    "pebibyte":"拍比字节","Pebibyte":"拍比字节",
}
SHORT = {
    "meter":"米","kilometer":"千米","centimeter":"厘米","millimeter":"毫米","micrometer":"微米","nanometer":"纳米",
    "mile":"英里","yard":"码","foot":"英尺","inch":"英寸","nautical mile":"海里",
    "square meter":"平方米","square kilometer":"平方千米","square centimeter":"平方厘米","square millimeter":"平方毫米",
    "square mile":"平方英里","square yard":"平方码","square foot":"平方英尺","square inch":"平方英寸",
    "cubic meter":"立方米","cubic centimeter":"立方厘米","cubic foot":"立方英尺","liter":"升","milliliter":"毫升",
    "kilogram":"千克","gram":"克","milligram":"毫克","microgram":"微克","metric ton":"公吨","pound":"磅","ounce":"盎司",
    "second":"秒","millisecond":"毫秒","microsecond":"微秒","nanosecond":"纳秒","minute":"分","hour":"小时","day":"天","week":"周","year":"年",
    "celsius":"°C","fahrenheit":"°F","kelvin":"K","byte":"字节","bit":"比特","watt":"瓦","kilowatt":"千瓦","joule":"焦耳",
    "pascal":"帕","bar":"巴","atmosphere":"大气压","degree":"°","radian":"弧度",
    "microarcsecond":"微角秒","Microarcsecond":"微角秒","milliarcsecond":"毫角秒","Milliarcsecond":"毫角秒",
    "microradian":"微弧度","milliradian":"毫弧度","urad":"微弧度","mrad":"毫弧度",
    "yasec":"微角秒","masec":"毫角秒",
    "poundal":"pdl","Poundal":"pdl","kilometer per liter":"km/L","Kilometer per Liter":"km/L",
    "fluid dram":"fl dr","Fluid Dram":"fl dr","BTU per minute":"BTU/min","BTU per Minute":"BTU/min",
    "horsepower":"HP","Horsepower":"HP","pascal":"Pa","Pascal":"Pa",
    "pound per square inch":"PSI","Pound per Square Inch":"PSI",
    "liter per 100 kilometers":"L/100km","gallon per 100 miles":"gal/100mi","mile per gallon":"mi/gal",
    "gallon":"gal","centiliter":"cL","pint":"pt","quart":"qt","cup":"cup","fluid ounce":"fl oz",
    "US gallon":"gal","UK gallon":"UK gal","UK pint":"UK pt","UK quart":"UK qt","UK fluid ounce":"UK fl oz",
    "teaspoon":"tsp","tablespoon":"tbsp","milliliter":"毫升","liter":"升",
    "foot pound":"ft·lb","Foot Pound":"ft·lb","dram":"dram","Dram":"dram",
    "long ton":"长吨","Long Ton":"长吨","short ton":"短吨","Short Ton":"短吨",
    "astronomical unit":"AU","Astronomical Unit":"AU","decimeter":"dm","Decimeter":"dm",
    "decare":"daa","Decare":"daa","stremma":"str","Stremma":"str",
    "Torr":"托","PSI":"磅/平方英寸","HP":"马力","metric tonne":"公吨","british thermal unit":"英热单位",
}
CATEGORIES = {
    "Area":"面积","Data":"数据","Energy":"能量","Length":"长度","Power":"功率","Pressure":"压力",
    "Speed":"速度","Temperature":"温度","Time":"时间","Volume":"体积","Weight":"重量","Currency":"货币",
}

def replace(path, pairs):
    p = SRC / path
    s = p.read_text()
    for old, new in pairs:
        if old not in s:
            raise RuntimeError(f"Expected source text not found in {path}: {old}")
        s = s.replace(old, new)
    p.write_text(s)

def main():
    # The upstream resource is an Apple binary property list. plistlib preserves its dictionary structure.
    strings = SRC / "layout/Library/Tweak Support/CalculateUnits.bundle/LocalizableUnits.strings"
    with strings.open("rb") as f:
        data = plistlib.load(f)
    untranslated_titles = []
    for key in list(data):
        suffix = None
        if key.endswith(" (Title)"):
            unit = key[:-8]
            suffix = "title"
        elif key.endswith(" (Short)"):
            unit = key[:-8]
            suffix = "short"
        if suffix:
            translated = (UNIT if suffix == "title" else SHORT).get(unit)
            if translated:
                data[key] = translated
            elif suffix == "title" and any(ch.isalpha() and ch.isascii() for ch in str(data[key])):
                untranslated_titles.append((key, data[key]))
    if untranslated_titles:
        details = ", ".join(f"{key}={value}" for key, value in untranslated_titles)
        raise RuntimeError("Untranslated unit titles remain; refusing to build: " + details)
    with strings.open("wb") as f:
        plistlib.dump(data, f, fmt=plistlib.FMT_BINARY, sort_keys=False)

    replace("CalculateUnits/CalculateUnitCategory.m", [
        ("_name = name;", "_name = (@{ @\"Area\": @\"面积\", @\"Data\": @\"数据\", @\"Energy\": @\"能量\", @\"Length\": @\"长度\", @\"Power\": @\"功率\", @\"Pressure\": @\"压力\", @\"Speed\": @\"速度\", @\"Temperature\": @\"温度\", @\"Time\": @\"时间\", @\"Volume\": @\"体积\", @\"Weight\": @\"重量\", @\"Currency\": @\"货币\", @\"Angle\": @\"角度\", @\"Force\": @\"力\", @\"Fuel\": @\"燃油经济性\" }[name] ?: name);")
    ])
    replace("CalculateUnits/CalculateUnit.m", [
        ("NSLocale *locale = [NSLocale currentLocale];", 'NSLocale *locale = [NSLocale localeWithLocaleIdentifier:@"zh_CN"];')
    ])
    replace("CCConversionDisplayView.mm", [
        ('CCUnitConversionDirection direction = [self.activeUnitDisplayView.accessibilityIdentifier isEqualToString:@"inputUnitDisplayView"];',
         'CCUnitConversionDirection direction = [self.activeUnitDisplayView.accessibilityIdentifier isEqualToString:@"inputUnitDisplayView"] ? CCUnitConversionDirectionInputToResult : CCUnitConversionDirectionResultToInput;')
    ])
    replace("CCUnitSelectionViewController.m", [
        ('initWithBarButtonSystemItem:UIBarButtonSystemItemDone target:self action:@selector(_close)', 'initWithTitle:@"完成" style:UIBarButtonItemStyleDone target:self action:@selector(_close)'),
        ('@"Search all units"', '@"搜索所有单位"')
    ])
    replace("CCUISearchResultViewController.m", [
        ('@"Recent Units"', '@"最近使用"'),
        ('@"Clear"', '@"清除"')
    ])
    replace("CCUICurrencyFooterView.m", [
        ('@"Last updated: Unknown"', '@"最后更新：未知"'),
        ('@"Last updated: %@"', '@"最后更新：%@"'),
        ('@"Yesterday"', '@"昨天"'),
        ('NSDateFormatter *timeFormatter = [[NSDateFormatter alloc] init];', 'NSDateFormatter *timeFormatter = [[NSDateFormatter alloc] init];\n        timeFormatter.locale = [NSLocale localeWithLocaleIdentifier:@"zh_CN"];'),
        ('NSDateFormatter *dateFormatter = [[NSDateFormatter alloc] init];', 'NSDateFormatter *dateFormatter = [[NSDateFormatter alloc] init];\n        dateFormatter.locale = [NSLocale localeWithLocaleIdentifier:@"zh_CN"];'),
        ('// MM/dd/yy', '// yyyy年M月d日')
    ])
    # Distinct package version while retaining upstream bundle identifier and injection target.
    control = SRC / "control"
    s = control.read_text().replace("Name: CalculatorConverter", "Name: CalculatorConverter 简体中文版")
    s = s.replace("Version: 1.0.1", "Version: 1.0.1-zhHans")
    s = s.replace("Architecture: iphoneos-arm", "Architecture: iphoneos-arm64")
    s = s.replace("Description: Add iOS 18 unit conversion to the Calculator app.", "Description: iOS 18 计算器单位换算功能（简体中文）")
    control.write_text(s)
    print("Simplified Chinese localization applied.")
    print(f"Translated {sum(1 for k in data if (k.endswith(' (Title)') and k[:-8] in UNIT) or (k.endswith(' (Short)') and k[:-8] in SHORT))} unit title/short-name entries.")

if __name__ == "__main__":
    main()
