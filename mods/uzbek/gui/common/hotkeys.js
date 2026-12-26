/**
 * Holds a map of scancode name -> user keyboard name
 */
var g_ScancodesMap;

/**
 * uzbek modi: tugmalar Mac klaviaturasidagi nomi bilan ko'rsatiladi (Ctrl -> Control, Alt -> Option,
 * Super -> Command). Windows/Linux nomlarini qaytarish: user.cfg ichida  uzbek.mackeys = "false"
 * uzbek mod: show keys by their Mac keyboard names; set uzbek.mackeys = "false" in user.cfg to turn off.
 */
var g_MacKeyNames = {
	"Ctrl": "Control",
	"Alt": "Option",
	"Super": "Command",
	"Return": "Return",
	"BackSpace": "Delete",
	"Backspace": "Delete",
	"Delete": "Fn+Delete"
};

function macKeyName(scancode, name)
{
	if (Engine.ConfigDB_GetValue("user", "uzbek.mackeys") === "false")
		return name;
	return g_MacKeyNames[scancode] || g_MacKeyNames[name] || name;
}

function hotkeySort(a, b)
{
	const specialKeys = ["Shift", "Alt", "Ctrl", "Super"];
	// Quick hack to put those first.
	if (specialKeys.indexOf(a) !== -1)
		a = ' ' + a;
	if (specialKeys.indexOf(b) !== -1)
		b = ' ' + b;
	return a.localeCompare(b, Engine.GetCurrentLocale().substr(0, 2), { "numeric": true });
}

function formatHotkeyCombination(comb, translateScancodes = true)
{
	if (!translateScancodes)
		return comb.sort(hotkeySort).join("+");

	if (!g_ScancodesMap)
		g_ScancodesMap = Engine.GetScancodeKeyNames();

	return comb.sort(hotkeySort).map(hk => macKeyName(hk, g_ScancodesMap[hk])).join("+");
}

/**
 * @return a sorted array when @param translateScancodes is false, a formatted string otherwise.
 */
function formatHotkeyCombinations(combinations, translateScancodes = true)
{
	if (!combinations || !combinations.length)
		return translateScancodes ? "" : [];

	const combs = combinations.map(x => formatHotkeyCombination(x, translateScancodes));
	combs.sort((a, b) => a.length - b.length || a - b);
	return translateScancodes ? combs.join(", ") : combs;
}
