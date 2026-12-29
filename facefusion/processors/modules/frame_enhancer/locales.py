from facefusion.types import Locales

LOCALES : Locales =\
{
	'en':
	{
		'help':
		{
			'model': 'choose the model responsible for enhancing the frame',
			'blend': 'blend the enhanced into the previous frame'
		},
		'uis':
		{
			'blend_slider': 'FRAME ENHANCER BLEND',
			'model_dropdown': 'FRAME ENHANCER MODEL'
		}
	},
	'ja':
	{
		'help':
		{
			'model': 'フレームを高画質化するモデルを選択する',
			'blend': '高画質化したフレームを元のフレームにブレンドする割合を指定する'
		},
		'uis':
		{
			'blend_slider': 'フレーム高画質化 ブレンド',
			'model_dropdown': 'フレーム高画質化モデル'
		}
	}
}
