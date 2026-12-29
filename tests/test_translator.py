from facefusion import translator
from facefusion.locales import LOCALES


def test_load() -> None:
	translator.load(LOCALES, __name__)

	assert __name__ in translator.LOCALE_POOL_SET


def test_get() -> None:
	previous_language = translator.CURRENT_LANGUAGE
	try:
		translator.CURRENT_LANGUAGE = 'en'
		assert translator.get('processing_stopped') == 'processing stopped'
		assert translator.get('help.run') == 'run the program'
		assert translator.get('invalid') is None

		translator.CURRENT_LANGUAGE = 'ja'
		assert translator.get('processing_stopped') == '処理を停止しました'
		assert translator.get('help.run') == 'プログラムを実行する'
		assert translator.get('invalid') is None

		translator.load(
		{
			'en':
			{
				'fallback_only': 'english fallback'
			},
			'ja': {}
		}, 'test_fallback')
		assert translator.get('fallback_only', 'test_fallback') == 'english fallback'
	finally:
		translator.CURRENT_LANGUAGE = previous_language
		translator.LOCALE_POOL_SET.pop('test_fallback', None)
