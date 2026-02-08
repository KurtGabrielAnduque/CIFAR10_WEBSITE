from django.apps import AppConfig
import tensorflow as tf
from django.conf import settings
import os

class FirstbackendConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'firstbackend'


    model = None

    def ready(self):
        # lets the define the path where our model located

        model_path = os.path.join(settings.BASE_DIR,'CIFAR_MODEL','cifar10_92.keras')

        # lets load the model in this configuration
        if self.model is None:
            print('LOADING THE CIFAR MODEL')
            FirstbackendConfig.model = tf.keras.models.load_model(model_path)
            print('model loaded successfully')
