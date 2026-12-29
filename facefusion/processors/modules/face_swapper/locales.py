from facefusion.types import Locales

LOCALES : Locales =\
{
	'en':
	{
		'help':
		{
			'model': 'choose the model responsible for swapping the face',
			'pixel_boost': 'choose the pixel boost resolution for the face swapper',
			'weight': 'specify the degree of weight applied to the face'
		},
		'uis':
		{
			'model_dropdown': 'FACE SWAPPER MODEL',
			'pixel_boost_dropdown': 'FACE SWAPPER PIXEL BOOST',
			'weight_slider': 'FACE SWAPPER WEIGHT'
		}
	},
	'ja':
	{
		'help':
		{
			'model': '顔を入れ替えるモデルを選択する',
			'pixel_boost': '顔入れ替えのピクセルブースト解像度を選択する',
			'weight': '顔に適用する重みを指定する'
		},
		'uis':
		{
			'model_dropdown': '顔入れ替えモデル',
			'pixel_boost_dropdown': '顔入れ替え ピクセルブースト',
			'weight_slider': '顔入れ替え 重み'
		}
	}
}
