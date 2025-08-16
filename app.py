from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

# Configure static folder for images
app.static_folder = 'static'

@app.route('/')
def index():
    """Main route to display the data analysis charts"""
    return render_template('index.html')

@app.route('/static/<filename>')
def static_files(filename):
    """Serve static files (images)"""
    return send_from_directory('static', filename)

@app.errorhandler(404)
def not_found_error(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    # Ensure static directory exists
    if not os.path.exists('static'):
        os.makedirs('static')
    
    # Run the app
    app.run(debug=True, host='0.0.0.0', port=5000)