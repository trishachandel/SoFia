from flask import Flask, request, render_template, send_file, jsonify
import os
from parser import extract_events
from laytime import calc_laytime
import pandas as pd
import uuid

app=Flask(__name__)
Upload_Folder="uploads"
Op_Folder="outputs"
os.makedirs(Upload_Folder, exist_ok=True)
os.makedirs(Op_Folder, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method=="POST":
        if "file" not in request.files:
            return "No file uploaded", 400
        file=request.files["file"]
        if file.filename=="":
            return "Filename empty", 400

        filepath=os.path.join(Upload_Folder, file.filename)
        file.save(filepath)
        events=extract_events(filepath)
        laytime_result=calc_laytime(events)
        summary=laytime_result[-1] if laytime_result else {}
        events_data=laytime_result[:-1] if len(laytime_result) > 1 else []
        output_id=str(uuid.uuid4())
        json_path=os.path.join(Op_Folder, f"{output_id}.json")
        csv_path=os.path.join(Op_Folder, f"{output_id}.csv")
        pd.DataFrame(laytime_result).to_json(json_path, orient="records", indent=2)
        pd.DataFrame(laytime_result).to_csv(csv_path, index=False)

        return render_template("result.html", 
                               events=events_data,
                               summary=summary,
                               json_file=f"/download/{output_id}.json",
                               csv_file=f"/download/{output_id}.csv")
    return render_template("index.html")

@app.route("/download/<filename>")
def download_file(filename):
    return send_file(os.path.join(Op_Folder, filename), as_attachment=True)

if __name__=="__main__":
    app.run(debug=True)