# Photo Archive Shrinker: JPG फ़ोटो का पूरा फ़ोल्डर छोटा करें, वापस लाने की सुविधा के साथ

![Photo Archive शब्दों के सामने स्कूटर की एक पुरानी फ़ोटो](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · **हिन्दी** · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Photo Archive Shrinker आपकी डिलीवर की जा चुकी JPG फ़ोटो को लगभग एक तिहाई साइज़ का कर देता है, ताकि आर्काइव कम जगह ले। यह आपके अपने Windows PC पर Google का jpegli एनकोडर इस्तेमाल करता है। पिक्सेल साइज़, EXIF, रेटिंग और कलर प्रोफ़ाइल वही रहते हैं, और हर मूल फ़ोटो एक अलग फ़ोल्डर में रखी जाती है।

<p align="center">
<a href="../../releases/latest/download/PhotoArchiveShrinker.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-7A6A00?style=for-the-badge&logoColor=white" alt="Windows के लिए डाउनलोड करें (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="टिप देकर सहयोग करें" height="46"></a>
</p>

**यही क्यों**

- **पूरे फ़ोल्डर के लिए undo**: मूल फ़ोटो अलग रखी जाती हैं और एक कमांड से लौट आती हैं
- **तेज़ और छोटी फ़ाइलें**: मेरे टेस्ट में Caesium से 1.6 गुना तेज़, लगभग बराबर नापी गई क्वालिटी पर 10% छोटी फ़ाइलें
- **शुरू से सुरक्षित**: पहले सिमुलेशन करता है और EXIF डेटा रखता है

> [!NOTE]
> **शुरुआती संस्करण (0.1)।** पूरा आर्काइव छोटा करने से पहले कुछ नमूनों को 100% पर मिलाकर देखें।

![डेमो: Photo Archive Shrinker](images/demo.gif)

## क्या-क्या जाँचा गया

| सेटअप | नतीजा |
| --- | --- |
| 90 एडिट की हुई फ़ोटो, Nikon Z 6II, 24 मेगापिक्सेल | 14 सेकंड में 0.75 GB से 0.20 GB। मेटाडेटा वही रहा और वापस लाई गई फ़ाइलें मूल जैसी ही निकलीं। |
| 36,606 डिलीवर की हुई फ़ोटो, मेरी पुरानी स्क्रिप्ट और उन्हीं एनकोडर सेटिंग के साथ | 148.7 GB से 39.4 GB, कोई गड़बड़ी नहीं |
| दूसरे कैमरों की फ़ोटो | जाँच नहीं हुई |

## यह क्या करता है

- सभी सबफ़ोल्डर में बहुत ऊँची क्वालिटी पर सेव की गई JPG ढूँढता है।
- उन्हें क्वालिटी 80 पर दोबारा सेव करता है। 100% पर मिलाने पर मुझे फ़र्क बहुत मुश्किल से दिखा।
- पहले से छोटी फ़ोटो छोड़ देता है, इसलिए दोबारा चलाने पर वे फिर से कंप्रेस नहीं होतीं।
- खराब फ़ाइलें, मोशन फ़ोटो और 10% से कम घटने वाली फ़ोटो छोड़ देता है।

## ज़रूरी चीज़ें

| क्या | ज़रूरी? | कहाँ से मिलेगा |
| --- | --- | --- |
| Windows 10 / 11 | हाँ | Windows 11 पर जाँचा गया |
| cjpegli 0.11.2 | हाँ | ZIP में शामिल। सोर्स से चलाने पर `get-cjpegli.ps1` इसे libjxl की आधिकारिक रिलीज़ से डाउनलोड करता है (52 MB)। |
| खाली जगह | हाँ | मूल फ़ोटो मिटाने तक, फ़ोटो के साइज़ का लगभग एक तिहाई |
| Python 3.11+ | नहीं | सिर्फ़ कोड सीधे चलाने के लिए: Python 3.11 या नया। ZIP के लिए इसकी ज़रूरत नहीं। |

## जल्दी शुरू करें

![चार कदम: मिलाएँ, सिमुलेशन, छोटा करें, वापस लाएँ](images/steps.png)

1. ZIP डाउनलोड करके एक्सट्रैक्ट करें और **shrink.exe** खोलें।
2. फ़ोटो वाला फ़ोल्डर विंडो में खींचकर लाएँ और Enter दबाएँ। पहली बार सिर्फ़ गिनती होती है, कुछ नहीं बदलता।
3. फ़ोटो छोटी करने के लिए `YES` लिखें।
4. नतीजा देखें। ठीक लगे तो `_originals` फ़ोल्डर खुद मिटाएँ: जगह तभी खाली होती है।

## आपका डेटा कैसे सुरक्षित रहता है

- मूल फ़ोटो `<फ़ोल्डर>_originals` में जाती हैं। यह टूल उन्हें कभी नहीं मिटाता।
- `--undo` उन्हें वापस रख देता है। छोटा करने के बाद एडिट की गई फ़ोटो को नहीं छेड़ता।
- कभी भी रोक सकते हैं; दोबारा चलाने पर काम वहीं से आगे बढ़ता है।
- कुछ भी अपलोड नहीं होता।

## कमांड लाइन

```powershell
git clone https://github.com/johhhnny-sins/photo-archive-shrinker
cd photo-archive-shrinker
powershell -ExecutionPolicy Bypass -File get-cjpegli.ps1
py shrink.py "D:\Photos\Wedding" --sample 5
py shrink.py "D:\Photos\Wedding"
py shrink.py "D:\Photos\Wedding" --run --exclude "album|print"
py shrink.py "D:\Photos\Wedding" --undo
```

## Claude Code, Codex या किसी और AI CLI के साथ इस्तेमाल

[`AGENTS.md`](AGENTS.md) AI एजेंट को बताता है कि सुरक्षित तरीके से काम कैसे करना है। क्लोन किए गए फ़ोल्डर में अपना टूल खोलें और यह पेस्ट करें:

> AGENTS.md पढ़ो। पहले सिमुलेशन चलाओ, नतीजा समझाओ और कुछ भी बदलने से पहले मुझसे पूछो।

## दूसरे टूल से तुलना

| टूल | कीमत | Windows के लिए डाउनलोड |
|---|---|---|
| **Photo Archive Shrinker** | **मुफ़्त** | **13 MB** |
| [Caesium 2.8.5](https://github.com/Lymphatus/caesium-image-compressor) | मुफ़्त | 22 MB |
| [JPEGmini Pro](https://jpegmini.com/pricing) | $59, बिना छूट के | – |

30 दिसंबर 2026 को जाँचा गया। Caesium और JPEGmini में विंडो है और वे ज़्यादा फ़ॉर्मैट सँभालते हैं। Photo Archive Shrinker पूरे JPG आर्काइव के लिए है: यह मूल फ़ोटो अलग रखता है और एक कमांड से उन्हें लौटा देता है।

स्पीड टेस्ट: 24 मेगापिक्सल की 40 फ़ोटो, 340 MB। Photo Archive Shrinker ने 4.9 सेकंड में 40 MB बनाए। Caesium (कमांड लाइन 1.5.0, क्वालिटी 83) ने 7.6 सेकंड में 44 MB बनाए; SSIMULACRA2 से नापी क्वालिटी लगभग बराबर रही। AMD Ryzen 5 5600X, Windows 11।

## अक्सर पूछे जाने वाले सवाल

**क्या क्वालिटी घटती है?** हाँ, थोड़ी सी: JPG कंप्रेशन वापस नहीं हो सकता। जिन फ़ोटो का बड़ा प्रिंट लेना हो या फिर से एडिट करना हो, उनकी मूल फ़ाइलें रखें।

**डिस्क में जगह क्यों नहीं बढ़ी?** क्योंकि मूल फ़ोटो अभी वहीं हैं। फ़ोटो जाँचकर `_originals` फ़ोल्डर मिटाने पर जगह खाली होगी।

**क्या यह RAW फ़ाइलों पर चलता है?** नहीं, सिर्फ़ JPG पर।

**क्या मैं क्वालिटी चुन सकता हूँ?** हाँ, `--quality` 60 से 95 तक। डिफ़ॉल्ट 80 है।

## और मुफ़्त टूल

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.hi.md): SD कार्ड को दो ड्राइव पर कॉपी करता है और हर फ़ाइल जाँचता है
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.hi.md): Lightroom Classic में एक साथ कई फ़ोटो का एक्सपोज़र और व्हाइट बैलेंस, आपकी अपनी एडिटिंग से सीखकर
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.hi.md): वे RAW फ़ोटो ढूँढता है जिन्हें आपने कभी एक्सपोर्ट नहीं किया और उन्हें अलग रखता है
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.hi.md): Android फ़ोन की फ़ोटो USB से PC पर कॉपी करता है और जाँचता है
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.hi.md): ADB से Android के बेकार ऐप बंद करता है, बिना रूट, वापस चालू किए जा सकते हैं
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.hi.md): रूट किए हुए LG webOS टीवी की मेमोरी खाली करता है
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.hi.md): विदेशी रेडियो को आपके PC पर टेक्स्ट में बदलता है, Claude के लिए MCP सर्वर के साथ
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.hi.md): WordPress के पेज और पोस्ट का इतिहास Git में रखता है

## योगदान दें

[issue](../../issues) में कैमरे का मॉडल, JPG एक्सपोर्ट करने वाला प्रोग्राम और दिखा हुआ संदेश लिखें। ग्राहकों की फ़ोटो पोस्ट न करें।

कोई सवाल या सुझाव है? [Discussions](../../discussions) में लिखें।

## लाइसेंस

[PolyForm Noncommercial 1.0.0](LICENSE)। मुफ़्त, आपके अपने पैसे लेकर किए गए फ़ोटो और वीडियो काम के लिए भी। इसे बेचने, सेवा के रूप में देने या किसी व्यावसायिक उत्पाद में शामिल करने से पहले [issue](../../issues) में पूछें। यह स्वतंत्र प्रोजेक्ट है, Google, Adobe, Nikon से इसका कोई संबंध नहीं। इस्तेमाल की ज़िम्मेदारी आपकी अपनी है। ZIP में libjxl का cjpegli शामिल है, जिस पर उसका अपना BSD लाइसेंस लागू है।

बैनर की दोनों फ़ोटो ([मुख्य फ़ोटो](https://pixabay.com/photos/bike-porto-portugal-3875191/), [अंगूठा दिखाता हाथ](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)) Pixabay से ली गई हैं और उन पर [Pixabay का कंटेंट लाइसेंस](https://pixabay.com/service/license-summary/) लागू रहता है।
