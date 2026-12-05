"""مولّد تلقائياً — مكتبة kaldi_native_fbank لـ APL.

مكتبة kaldi_native_fbank للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kaldi_native_fbank، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KALDI_NATIVE_FBANK_FUNCS = {
    "كالدي_ناتيف_فبانك_I_ستفت": "kaldi_native_fbank.IStft",
    "كالدي_ناتيف_فبانك_I_ستفت_كومبوت": "kaldi_native_fbank.IStft.compute",
    "كالدي_ناتيف_فبانك_بروسيس_بيتش_خيارات": "kaldi_native_fbank.ProcessPitchOptions",
    "كالدي_ناتيف_فبانك_بيتش_يكستراكتيون_خيارات": "kaldi_native_fbank.PitchExtractionOptions",
    "كالدي_ناتيف_فبانك_راو_اوديو_سامبليس_خيارات": "kaldi_native_fbank.RawAudioSamplesOptions",
    "كالدي_ناتيف_فبانك_راو_اوديو_سامبليس_خيارات_اس_قاموس": "kaldi_native_fbank.RawAudioSamplesOptions.as_dict",
    "كالدي_ناتيف_فبانك_راو_اوديو_سامبليس_خيارات_فروم_قاموس": "kaldi_native_fbank.RawAudioSamplesOptions.from_dict",
    "كالدي_ناتيف_فبانك_رفت": "kaldi_native_fbank.Rfft",
    "كالدي_ناتيف_فبانك_رفت_كومبوت": "kaldi_native_fbank.Rfft.compute",
    "كالدي_ناتيف_فبانك_سبليك_خيارات": "kaldi_native_fbank.SpliceOptions",
    "كالدي_ناتيف_فبانك_ستفت": "kaldi_native_fbank.Stft",
    "كالدي_ناتيف_فبانك_ستفت_إعداد": "kaldi_native_fbank.StftConfig",
    "كالدي_ناتيف_فبانك_ستفت_كومبوت": "kaldi_native_fbank.Stft.compute",
    "كالدي_ناتيف_فبانك_ستفت_نتيجة": "kaldi_native_fbank.StftResult",
    "كالدي_ناتيف_فبانك_فبانك_خيارات": "kaldi_native_fbank.FbankOptions",
    "كالدي_ناتيف_فبانك_فبانك_خيارات_اس_قاموس": "kaldi_native_fbank.FbankOptions.as_dict",
    "كالدي_ناتيف_فبانك_فبانك_خيارات_فروم_قاموس": "kaldi_native_fbank.FbankOptions.from_dict",
    "كالدي_ناتيف_فبانك_فرام_يكستراكتيون_خيارات": "kaldi_native_fbank.FrameExtractionOptions",
    "كالدي_ناتيف_فبانك_فرام_يكستراكتيون_خيارات_اس_قاموس": "kaldi_native_fbank.FrameExtractionOptions.as_dict",
    "كالدي_ناتيف_فبانك_فرام_يكستراكتيون_خيارات_فروم_قاموس": "kaldi_native_fbank.FrameExtractionOptions.from_dict",
    "كالدي_ناتيف_فبانك_فرق_خيارات": "kaldi_native_fbank.DeltaOptions",
    "كالدي_ناتيف_فبانك_فيتور_ترانسفورم": "kaldi_native_fbank.FeatureTransform",
    "كالدي_ناتيف_فبانك_فيتور_ترانسفورم_ابلي": "kaldi_native_fbank.FeatureTransform.apply",
    "كالدي_ناتيف_فبانك_فيتور_ترانسفورم_اقرأ": "kaldi_native_fbank.FeatureTransform.read",
    "كالدي_ناتيف_فبانك_فيتور_ترانسفورم_هل_افين": "kaldi_native_fbank.FeatureTransform.is_affine",
    "كالدي_ناتيف_فبانك_فيتور_نافذة_فونكتيون": "kaldi_native_fbank.FeatureWindowFunction",
    "كالدي_ناتيف_فبانك_فيتور_نافذة_فونكتيون_ابلي": "kaldi_native_fbank.FeatureWindowFunction.apply",
    "كالدي_ناتيف_فبانك_كمفن_اكومولاتور": "kaldi_native_fbank.CmvnAccumulator",
    "كالدي_ناتيف_فبانك_كمفن_اكومولاتور_أضف": "kaldi_native_fbank.CmvnAccumulator.add",
    "كالدي_ناتيف_فبانك_كمفن_اكومولاتور_راكم": "kaldi_native_fbank.CmvnAccumulator.accumulate",
    "كالدي_ناتيف_فبانك_كمفن_خيارات": "kaldi_native_fbank.CmvnOptions",
    "كالدي_ناتيف_فبانك_مفك_خيارات": "kaldi_native_fbank.MfccOptions",
    "كالدي_ناتيف_فبانك_مفك_خيارات_اس_قاموس": "kaldi_native_fbank.MfccOptions.as_dict",
    "كالدي_ناتيف_فبانك_مفك_خيارات_فروم_قاموس": "kaldi_native_fbank.MfccOptions.from_dict",
    "كالدي_ناتيف_فبانك_ميل_بانكس": "kaldi_native_fbank.MelBanks",
    "كالدي_ناتيف_فبانك_ميل_بانكس_جلب_ماتريكس": "kaldi_native_fbank.MelBanks.get_matrix",
    "كالدي_ناتيف_فبانك_ميل_بانكس_خيارات": "kaldi_native_fbank.MelBanksOptions",
    "كالدي_ناتيف_فبانك_ميل_بانكس_خيارات_اس_قاموس": "kaldi_native_fbank.MelBanksOptions.as_dict",
    "كالدي_ناتيف_فبانك_ميل_بانكس_خيارات_فروم_قاموس": "kaldi_native_fbank.MelBanksOptions.from_dict",
    "كالدي_ناتيف_فبانك_ميل_بانكس_كومبوت": "kaldi_native_fbank.MelBanks.compute",
    "كالدي_ناتيف_فبانك_ميل_بانكس_ميل_سكال": "kaldi_native_fbank.MelBanks.mel_scale",
    "كالدي_ناتيف_فبانك_ميل_بانكس_ميل_سكال_سلاني": "kaldi_native_fbank.MelBanks.mel_scale_slaney",
    "كالدي_ناتيف_فبانك_ميل_بانكس_ينفيرس_ميل_سكال": "kaldi_native_fbank.MelBanks.inverse_mel_scale",
    "كالدي_ناتيف_فبانك_ميل_بانكس_ينفيرس_ميل_سكال_سلاني": "kaldi_native_fbank.MelBanks.inverse_mel_scale_slaney",
    "كالدي_ناتيف_فبانك_نيمو_فبانك_خيارات": "kaldi_native_fbank.NemoFbankOptions",
    "كالدي_ناتيف_فبانك_نيمو_فبانك_خيارات_اس_قاموس": "kaldi_native_fbank.NemoFbankOptions.as_dict",
    "كالدي_ناتيف_فبانك_نيمو_فبانك_خيارات_فروم_قاموس": "kaldi_native_fbank.NemoFbankOptions.from_dict",
    "كالدي_ناتيف_فبانك_ونلين_بيتش": "kaldi_native_fbank.OnlinePitch",
    "كالدي_ناتيف_فبانك_ونلين_بيتش_اكسيبت_وافيفورم": "kaldi_native_fbank.OnlinePitch.accept_waveform",
    "كالدي_ناتيف_فبانك_ونلين_بيتش_جلب_فرام": "kaldi_native_fbank.OnlinePitch.get_frame",
    "كالدي_ناتيف_فبانك_ونلين_بيتش_هل_آخر_فرام": "kaldi_native_fbank.OnlinePitch.is_last_frame",
    "كالدي_ناتيف_فبانك_ونلين_بيتش_ينبوت_فينيشيد": "kaldi_native_fbank.OnlinePitch.input_finished",
    "كالدي_ناتيف_فبانك_ونلين_راو_اوديو_سامبليس": "kaldi_native_fbank.OnlineRawAudioSamples",
    "كالدي_ناتيف_فبانك_ونلين_راو_اوديو_سامبليس_اسحب": "kaldi_native_fbank.OnlineRawAudioSamples.pop",
    "كالدي_ناتيف_فبانك_ونلين_راو_اوديو_سامبليس_اكسيبت_وافيفورم": "kaldi_native_fbank.OnlineRawAudioSamples.accept_waveform",
    "كالدي_ناتيف_فبانك_ونلين_راو_اوديو_سامبليس_جلب_فرام": "kaldi_native_fbank.OnlineRawAudioSamples.get_frame",
    "كالدي_ناتيف_فبانك_ونلين_راو_اوديو_سامبليس_هل_آخر_فرام": "kaldi_native_fbank.OnlineRawAudioSamples.is_last_frame",
    "كالدي_ناتيف_فبانك_ونلين_راو_اوديو_سامبليس_ينبوت_فينيشيد": "kaldi_native_fbank.OnlineRawAudioSamples.input_finished",
    "كالدي_ناتيف_فبانك_ونلين_فبانك": "kaldi_native_fbank.OnlineFbank",
    "كالدي_ناتيف_فبانك_ونلين_فبانك_اسحب": "kaldi_native_fbank.OnlineFbank.pop",
    "كالدي_ناتيف_فبانك_ونلين_فبانك_اكسيبت_وافيفورم": "kaldi_native_fbank.OnlineFbank.accept_waveform",
    "كالدي_ناتيف_فبانك_ونلين_فبانك_جلب_فرام": "kaldi_native_fbank.OnlineFbank.get_frame",
    "كالدي_ناتيف_فبانك_ونلين_فبانك_هل_آخر_فرام": "kaldi_native_fbank.OnlineFbank.is_last_frame",
    "كالدي_ناتيف_فبانك_ونلين_فبانك_ينبوت_فينيشيد": "kaldi_native_fbank.OnlineFbank.input_finished",
    "كالدي_ناتيف_فبانك_ونلين_كمفن": "kaldi_native_fbank.OnlineCmvn",
    "كالدي_ناتيف_فبانك_ونلين_كمفن_اكسيبت_فيتور": "kaldi_native_fbank.OnlineCmvn.accept_feature",
    "كالدي_ناتيف_فبانك_ونلين_كمفن_اكسيبت_فيتوريس": "kaldi_native_fbank.OnlineCmvn.accept_features",
    "كالدي_ناتيف_فبانك_ونلين_كمفن_جلب_حالة": "kaldi_native_fbank.OnlineCmvn.get_state",
    "كالدي_ناتيف_فبانك_ونلين_كمفن_حالة": "kaldi_native_fbank.OnlineCmvnState",
    "كالدي_ناتيف_فبانك_ونلين_كمفن_خيارات": "kaldi_native_fbank.OnlineCmvnOptions",
    "كالدي_ناتيف_فبانك_ونلين_كمفن_سموث_ونلين_كمفن_إحصاءات": "kaldi_native_fbank.OnlineCmvn.smooth_online_cmvn_stats",
    "كالدي_ناتيف_فبانك_ونلين_كمفن_فريز": "kaldi_native_fbank.OnlineCmvn.freeze",
    "كالدي_ناتيف_فبانك_ونلين_مفك": "kaldi_native_fbank.OnlineMfcc",
    "كالدي_ناتيف_فبانك_ونلين_مفك_اسحب": "kaldi_native_fbank.OnlineMfcc.pop",
    "كالدي_ناتيف_فبانك_ونلين_مفك_اكسيبت_وافيفورم": "kaldi_native_fbank.OnlineMfcc.accept_waveform",
    "كالدي_ناتيف_فبانك_ونلين_مفك_جلب_فرام": "kaldi_native_fbank.OnlineMfcc.get_frame",
    "كالدي_ناتيف_فبانك_ونلين_مفك_هل_آخر_فرام": "kaldi_native_fbank.OnlineMfcc.is_last_frame",
    "كالدي_ناتيف_فبانك_ونلين_مفك_ينبوت_فينيشيد": "kaldi_native_fbank.OnlineMfcc.input_finished",
    "كالدي_ناتيف_فبانك_ونلين_نيمو_فبانك": "kaldi_native_fbank.OnlineNemoFbank",
    "كالدي_ناتيف_فبانك_ونلين_نيمو_فبانك_اكسيبت_وافيفورم": "kaldi_native_fbank.OnlineNemoFbank.accept_waveform",
    "كالدي_ناتيف_فبانك_ونلين_نيمو_فبانك_جلب_فراميس": "kaldi_native_fbank.OnlineNemoFbank.get_frames",
    "كالدي_ناتيف_فبانك_ونلين_نيمو_فبانك_هل_آخر_فرام": "kaldi_native_fbank.OnlineNemoFbank.is_last_frame",
    "كالدي_ناتيف_فبانك_ونلين_نيمو_فبانك_ينبوت_فينيشيد": "kaldi_native_fbank.OnlineNemoFbank.input_finished",
    "كالدي_ناتيف_فبانك_ونلين_وهيسبير_فبانك": "kaldi_native_fbank.OnlineWhisperFbank",
    "كالدي_ناتيف_فبانك_ونلين_وهيسبير_فبانك_اسحب": "kaldi_native_fbank.OnlineWhisperFbank.pop",
    "كالدي_ناتيف_فبانك_ونلين_وهيسبير_فبانك_اكسيبت_وافيفورم": "kaldi_native_fbank.OnlineWhisperFbank.accept_waveform",
    "كالدي_ناتيف_فبانك_ونلين_وهيسبير_فبانك_جلب_فرام": "kaldi_native_fbank.OnlineWhisperFbank.get_frame",
    "كالدي_ناتيف_فبانك_ونلين_وهيسبير_فبانك_هل_آخر_فرام": "kaldi_native_fbank.OnlineWhisperFbank.is_last_frame",
    "كالدي_ناتيف_فبانك_ونلين_وهيسبير_فبانك_ينبوت_فينيشيد": "kaldi_native_fbank.OnlineWhisperFbank.input_finished",
    "كالدي_ناتيف_فبانك_وهيسبير_فيتور_خيارات": "kaldi_native_fbank.WhisperFeatureOptions",
    "كالدي_ناتيف_فبانك_وهيسبير_فيتور_خيارات_اس_قاموس": "kaldi_native_fbank.WhisperFeatureOptions.as_dict",
    "كالدي_ناتيف_فبانك_وهيسبير_فيتور_خيارات_فروم_قاموس": "kaldi_native_fbank.WhisperFeatureOptions.from_dict",
}

KALDI_NATIVE_FBANK_CONSTS = {
}

IMPORT_MODULES = ['kaldi_native_fbank']
IMPORT_CHECK = r"(?<![\w.])(?:kaldi_native_fbank)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KALDI_NATIVE_FBANK_HELP = [
    "# kaldi_native_fbank - مكتبة kaldi_native_fbank للغة APL",
]

_KALDI_NATIVE_FBANK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kaldi_native_fbank_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KALDI_NATIVE_FBANK_CONSTS:
        return KALDI_NATIVE_FBANK_CONSTS[word]
    if word in KALDI_NATIVE_FBANK_FUNCS:
        return KALDI_NATIVE_FBANK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KALDI_NATIVE_FBANK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KALDI_NATIVE_FBANK_TOKEN.sub(_kaldi_native_fbank_replace, text)
