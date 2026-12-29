from facefusion.types import Locales

LOCALES : Locales =\
{
	'en':
	{
		'help':
		{
			'model': 'choose the model responsible for aging the face',
			'direction': 'specify the direction in which the age should be modified'
		},
		'uis':
		{
			'direction_slider': 'AGE MODIFIER DIRECTION',
			'model_dropdown': 'AGE MODIFIER MODEL'
		}
	},
	'ja':
	{
		'help':
		{
			'model': '顔の年齢を変更するモデルを選択する',
			'direction': '年齢を変更する方向（若返り／老化）を指定する'
		},
		'uis':
		{
			'direction_slider': '年齢変更の方向',
			'model_dropdown': '年齢変更モデル'
		}
	}
}
