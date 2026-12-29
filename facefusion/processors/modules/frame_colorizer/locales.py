from facefusion.types import Locales

LOCALES : Locales =\
{
	'en':
	{
		'help':
		{
			'model': 'choose the model responsible for colorizing the frame',
			'size': 'specify the frame size provided to the frame colorizer',
			'blend': 'blend the colorized into the previous frame'
		},
		'uis':
		{
			'blend_slider': 'FRAME COLORIZER BLEND',
			'model_dropdown': 'FRAME COLORIZER MODEL',
			'size_dropdown': 'FRAME COLORIZER SIZE'
		}
	},
	'ja':
	{
		'help':
		{
			'model': 'フレームをカラー化するモデルを選択する',
			'size': 'フレームカラー化に渡すフレームサイズを指定する',
			'blend': 'カラー化したフレームを元のフレームにブレンドする割合を指定する'
		},
		'uis':
		{
			'blend_slider': 'フレームカラー化 ブレンド',
			'model_dropdown': 'フレームカラー化モデル',
			'size_dropdown': 'フレームカラー化 サイズ'
		}
	}
}
