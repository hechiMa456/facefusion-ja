from facefusion.types import Locales

LOCALES : Locales =\
{
	'en':
	{
		'help':
		{
			'model': 'choose the model responsible for swapping the face',
			'morph': 'morph between source face and target faces'
		},
		'uis':
		{
			'model_dropdown': 'DEEP SWAPPER MODEL',
			'morph_slider': 'DEEP SWAPPER MORPH'
		}
	},
	'ja':
	{
		'help':
		{
			'model': '顔を入れ替えるモデルを選択する',
			'morph': 'ソース顔とターゲット顔のモーフィング強度を指定する'
		},
		'uis':
		{
			'model_dropdown': 'ディープスワッパーモデル',
			'morph_slider': 'ディープスワッパー モーフィング'
		}
	}
}
