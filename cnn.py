import tensorflow as tf
import keras
from keras import layers

training_dataset = keras.utils.image_dataset_from_directory("data",
                                                            image_size=(255, 255),
                                                            batch_size=32,
                                                            shuffle=True)

class_names = training_dataset.class_names


cnn_model = keras.Sequential([
    layers.Rescaling(1.0 / 255),
    layers.Conv2D(32, 3, activation="relu"),
    layers.MaxPooling2D(),
    layers.Conv2D(64, 3, activation="relu"),
    layers.MaxPooling2D(),
    layers.Conv2D(128, 3, activation="relu"),
    layers.MaxPooling2D(),
    layers.Flatten(),
    layers.Dense(128, activation="relu"),
    layers.Dense(64, activation="relu"),
    layers.Dense(32, activation="relu"),
    layers.Dense(len(class_names), activation="softmax")
])

cnn_model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])

cnn_model.fit(training_dataset, epochs=20, verbose=1)