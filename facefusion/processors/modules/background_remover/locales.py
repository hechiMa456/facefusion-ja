from facefusion.types import Locales

LOCALES : Locales =\
{
	'en':
	{
		'help':
		{
			'model': 'choose the model responsible for removing the background',
			'fill_color': 'apply red, green, blue and alpha values to the background',
			'despill_color': 'remove red, green, blue and alpha values from the foreground'
		},
		'uis':
		{
			'model_dropdown': 'BACKGROUND REMOVER MODEL',
			'fill_color_red_number': 'FILL COLOR RED',
			'fill_color_green_number': 'FILL COLOR GREEN',
			'fill_color_blue_number': 'FILL COLOR BLUE',
			'fill_color_alpha_number': 'FILL COLOR ALPHA',
			'despill_color_red_number': 'DESPILL COLOR RED',
			'despill_color_green_number': 'DESPILL COLOR GREEN',
			'despill_color_blue_number': 'DESPILL COLOR BLUE',
			'despill_color_alpha_number': 'DESPILL COLOR ALPHA'
		}
	},
	'ja':
	{
		'help':
		{
			'model': '背景を除去するモデルを選択する',
			'fill_color': '背景に適用する赤・緑・青・アルファ値を指定する',
			'despill_color': '前景から除去する赤・緑・青・アルファ値を指定する'
		},
		'uis':
		{
			'model_dropdown': '背景除去モデル',
			'fill_color_red_number': '塗りつぶし色 (赤)',
			'fill_color_green_number': '塗りつぶし色 (緑)',
			'fill_color_blue_number': '塗りつぶし色 (青)',
			'fill_color_alpha_number': '塗りつぶし色 (不透明度)',
			'despill_color_red_number': 'デスピル色 (赤)',
			'despill_color_green_number': 'デスピル色 (緑)',
			'despill_color_blue_number': 'デスピル色 (青)',
			'despill_color_alpha_number': 'デスピル色 (不透明度)'
		}
	}
}
