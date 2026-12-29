from facefusion.types import Locales

LOCALES : Locales =\
{
	'en':
	{
		'help':
		{
			'model': 'choose the model responsible for enhancing the face',
			'blend': 'blend the enhanced into the previous face',
			'weight': 'specify the degree of weight applied to the face'
		},
		'uis':
		{
			'blend_slider': 'FACE ENHANCER BLEND',
			'model_dropdown': 'FACE ENHANCER MODEL',
			'weight_slider': 'FACE ENHANCER WEIGHT'
		}
	},
	'ja':
	{
		'help':
		{
			'model': '顔を高画質化するモデルを選択する',
			'blend': '高画質化した顔を元の顔にブレンドする割合を指定する',
			'weight': '顔に適用する重みを指定する'
		},
		'uis':
		{
			'blend_slider': '顔高画質化 ブレンド',
			'model_dropdown': '顔高画質化モデル',
			'weight_slider': '顔高画質化 重み'
		}
	}
}
