from flask import Flask, render_template, request
import os

app = Flask(__name__)

# Tell Flask where to save the uploaded videos
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# 1. The Home Page Route (Where admin logs in or uploads)
@app.route('/')
def index():
    return render_template('index.html')

# 2. The Upload Route (Receives the 4 videos from the HTML form)
@app.route('/process', methods=['POST'])
def process_videos():
    # Save the 4 videos uploaded by the user
    for i in range(1, 5):
        video_file = request.files.get(f'lane_{i}')
        if video_file:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], f'lane_{i}.mp4')
            video_file.save(filepath)
    
    # In a full app, you would pass these saved videos to your traffic_logic.py here
    # For now, we will send dummy data to the dashboard to test the charts
    traffic_data = {
        'lane_1': 45,
        'lane_2': 12,
        'lane_3': 30,
        'lane_4': 5
    }
    
    return render_template('dashboard.html', data=traffic_data)

if __name__ == '__main__':
    app.run(debug=True)