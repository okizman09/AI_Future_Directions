import os
import tempfile
import numpy as np
import tensorflow as tf
from src.convert_week6 import convert


def test_convert_smoke():
    model = tf.keras.Sequential([
        tf.keras.layers.InputLayer(input_shape=(224,224,3)),
        tf.keras.layers.Conv2D(8, 3, activation='relu'),
        tf.keras.layers.GlobalAveragePooling2D(),
        tf.keras.layers.Dense(3, activation='softmax')
    ])
    tmpdir = tempfile.mkdtemp()
    saved_model_dir = os.path.join(tmpdir, 'saved_model')
    model.save(saved_model_dir)

    out_path = os.path.join(tmpdir, 'model.tflite')
    convert(saved_model_dir, out_path, quantize=None)
    assert os.path.exists(out_path)
