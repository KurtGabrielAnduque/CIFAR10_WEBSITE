from django.shortcuts import render
from .apps import FirstbackendConfig
import numpy as np
from PIL import Image
import io
# Create your views here.

CIFAR_CLASS = ['airplane', 'car', 'bird', 'cat', 'deer', 'dog', 'frog', 'horse', 'ship', 'truck']




def predict(request):

    if request.method == 'POST' and request.FILES.get('image'):
        img_file = request.FILES['image']

        # after getting the file we need to convert it to RGB
        img = Image.open(img_file).convert('RGB')

        # and resize to match the 32 32 shape of the image the we trained with our model
        img = img.resize((32,32))

        mean = np.mean(np.array(img))
        std = np.std(np.array(img))

        img_array = (np.array(img) - mean) / (std + 1e-8)

        img_array = np.expand_dims(img_array, axis = 0)

        model = FirstbackendConfig.model

        predictions = model.predict(img_array)

        predicted_class = np.argmax(predictions[0])
        label = CIFAR_CLASS[predicted_class]
        confidence_level = f'{round(np.max(predictions[0]) * 100,2)}'
        
        return render(request, 'cifarweb/homepage.html', { 'label': label, 'confidence': confidence_level})

    return render(request, 'cifarweb/homepage.html')