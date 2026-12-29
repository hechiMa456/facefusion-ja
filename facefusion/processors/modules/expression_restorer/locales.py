from facefusion.types import Locales

LOCALES : Locales =\
{
	'en':
	{
		'help':
		{
			'model': 'choose the model responsible for restoring the expression',
			'factor': 'restore factor of expression from the target face',
			'areas': 'choose the items used for the expression areas (choices: {choices})'
		},
		'uis':
		{
			'model_dropdown': 'EXPRESSION RESTORER MODEL',
			'factor_slider': 'EXPRESSION RESTORER FACTOR',
			'areas_checkbox_group': 'EXPRESSION RESTORER AREAS'
		}
	},
	'ja':
	{
		'help':
		{
			'model': '表情を復元するモデルを選択する',
			'factor': 'ターゲット顔からの表情復元強度を指定する',
			'areas': '表情復元の対象エリアを選択する (選択肢: {choices})'
		},
		'uis':
		{
			'model_dropdown': '表情復元モデル',
			'factor_slider': '表情復元強度',
			'areas_checkbox_group': '表情復元エリア'
		}
	}
}
