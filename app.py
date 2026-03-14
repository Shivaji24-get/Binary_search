from flask import Flask,render_template,request
import logging

# Configure logging to both console and file
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),  # Save to file
        logging.StreamHandler()         # Also show in console
    ]
)

app = Flask(__name__)

@app.route('/')
def home():
	return render_template('index.html')

@app.route('/test')
def test():
	return "App is working! Binary search test: 10 is at index 3"

@app.route('/search',methods=['POST'])
def search():
	try:
		# Debug: Check what form data we're receiving
		logging.info(f"Form data received: {request.form}")
		
		if 'number' not in request.form:
			logging.error("No 'number' field in form data")
			return render_template('search.html', result=-1)
		
		target = int(request.form['number'])
		logging.info(f"Searching for number: {target}")
		arr = [2, 3, 4, 10, 40]
		result = binary_search(arr, target)
		
		if result != -1:
			logging.info(f"Number {target} found at index {result}")
		else:
			logging.warning(f"Number {target} not found in array")
		
		return render_template('search.html', result=result)
		
	except ValueError as e:
		logging.error(f"ValueError: {e} - Could not convert to int")
		return render_template('search.html', result=-1)
	except Exception as e:
		logging.error(f"Unexpected error: {e}")
		return render_template('search.html', result=-1)

def binary_search(arr,target):
	low = 0
	high = len(arr)-1
	while low<=high:
		mid = (low+high)//2
		if arr[mid]<target:
			low = mid+1
		elif arr[mid]>target:
			high=mid-1
		else:
			return mid
	return -1

if __name__ == '__main__':
	app.run(debug=True)
