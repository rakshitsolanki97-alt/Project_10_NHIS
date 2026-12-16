# Custom OCR Using YOLOv3 and Tesseract

## Project Overview
This project focuses on extracting text from laboratory test report images using Optical Character Recognition (OCR).

It uses Python, OpenCV and Tesseract OCR for image preprocessing and text extraction. A custom YOLOv3 model was also configured and trained for table-region detection.

## Technologies Used
- Python
- Google Colab
- Darknet YOLOv3
- OpenCV
- Tesseract OCR
- PyTesseract
- Google Drive

## Project Workflow
1. Dataset collection and preparation.
2. Image annotation for table regions.
3. Custom YOLOv3 configuration and preliminary training.
4. Table cropping using annotation coordinates.
5. Image preprocessing:
   - Image resizing (3x)
   - Grayscale conversion
   - Gaussian Blur
   - Otsu Thresholding
6. Text extraction using Tesseract OCR.
7. Exporting extracted text into CSV format.

## Dataset Information
- Total Images: 100
- Valid Annotated Images: 92
- Empty or Invalid Annotations: 8
- Number of Classes: 1
- Class Name: `test_results_table`

## OCR Results
- Images Processed: 92
- Non-empty OCR Outputs: 92
- Output Format: CSV
- Output File: `custom_ocr_results.csv`

**Note:** Non-empty OCR output does not represent 100% OCR accuracy. Character-level accuracy has not yet been evaluated.

## Model Training and Limitations
- YOLOv3 was trained for 50 iterations as a preliminary experiment.
- The trained model did not produce visible detections in the tested sample.
- Current batch OCR processing uses annotation-based table cropping rather than YOLO-predicted bounding boxes.
- OCR results may contain recognition errors.
- Ground-truth comparison and accuracy evaluation are future improvements.

## Project Structure
```text
Custom_OCR_Project/
│
├── Custom_OCR.py
├── README.md
├── yolov3_custom.cfg
├── obj.names
├── annotations_final_auto/
├── yolov3_dataset/
│   └── images/
└── results/
    ├── custom_ocr_results.csv
    ├── all_images_ocr_results.csv
    └── final_project_summary.txt
```

## Future Scope
- Improve YOLOv3 object detection performance.
- Improve OCR accuracy through advanced image preprocessing.
- Perform ground-truth comparison and accuracy evaluation.
- Explore AWS cloud deployment.
