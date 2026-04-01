import os
import urllib.request

# Create models folder if not exists
if not os.path.exists("models"):
    os.makedirs("models")

# Files to download
files = {
    "models/res10_300x300_ssd_iter_140000.caffemodel":
    "https://raw.githubusercontent.com/opencv/opencv_3rdparty/dnn_samples_face_detector_20170830/res10_300x300_ssd_iter_140000.caffemodel",

    "models/deploy.prototxt":
    "https://raw.githubusercontent.com/opencv/opencv/master/samples/dnn/face_detector/deploy.prototxt",

    "models/age_net.caffemodel":
    "https://github.com/GilLevi/AgeGenderDeepLearning/raw/master/models/age_net.caffemodel",

    "models/age_deploy.prototxt":
    "https://raw.githubusercontent.com/spmallick/learnopencv/master/AgeGender/age_deploy.prototxt"
}

# Download files if not exist
for path, url in files.items():
    if not os.path.exists(path):
        print(f"Downloading {path}...")
        urllib.request.urlretrieve(url, path)
        print("Done ✅")
