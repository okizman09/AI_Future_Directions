import numpy as np
import tensorflow as tf
from src.train_week6 import build_model


def test_train_smoke():
    X = np.random.randint(0, 255, size=(10,224,224,3), dtype=np.uint8).astype('float32')/255.0
    y = np.random.randint(0, 3, size=(10,))

    model = build_model(num_classes=3)
    history = model.fit(X, y, epochs=1, batch_size=2, verbose=0)
    assert 'loss' in history.history
