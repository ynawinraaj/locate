from flask import Flask,render_templates,request,josnfy
from geopy.geocoders import Nominatim

app = Flask(__name__)


geo.locator =Nominatim(user_agent="locate_me_app")


@app.route("/")
def home():
    return render_templates("locate.html")


@app.route("/geocode",methods=["POST"])
def geocode():
    location = request.json.get("location")
    if not location:
        return jsonify({"error":"location is requierd"}),400
    
    
    location =geolocator.geocode(location)
    if location:
        return jsonify({
            "latitude":location.latitude,
            "longitude":location.longitude,
            "display_name":location.address
        })
    else:
        return jsonify({"error":"location not found"}),404
    
if __name__ =="__main__":
    app.run(debug=True)