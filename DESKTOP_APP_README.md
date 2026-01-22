# Excel to PDF Form Filling - Desktop Application

## 🖥️ Overview

This desktop application provides a user-friendly graphical interface for the Excel to PDF form filling automation system. It eliminates the need for command-line operations and makes the form filling process accessible to non-technical users.

## 🚀 Quick Start

### For Windows Users (Recommended)

1. **Double-click `run_desktop_app.bat`** - This will automatically:
   - Check for Python installation
   - Install required dependencies
   - Launch the desktop application

### For All Users

1. **Run the launcher script:**
   ```bash
   python run_desktop_app.py
   ```

2. **Or run directly:**
   ```bash
   python desktop_app.py
   ```

## 📋 Features

### 🎯 User-Friendly Interface
- **Tabbed Interface**: Organized into File Selection, Data Preview, Processing, and Settings
- **File Browsing**: Easy file selection with browse buttons
- **Real-time Preview**: See extracted data before processing
- **Progress Tracking**: Visual progress bars and status updates
- **Error Handling**: User-friendly error messages and guidance

### 📁 File Management
- **Excel File Selection**: Browse and select Excel files (.xlsx, .xls)
- **PDF Template Selection**: Choose appropriate PDF templates
- **Output Directory**: Specify where filled forms will be saved
- **Adoption Agreement**: Optional PDF for CRA forms

### 🔄 Form Processing
- **CRA Applications**: Complete CRA form filling with all sections
- **Schwab Joint Applications**: Schwab form automation
- **Data Extraction**: Automatic Excel data extraction
- **Template Management**: Uses existing template system

### 📊 Data Preview
- **Excel Data Preview**: View extracted client information
- **Adoption Data Preview**: Review employer information
- **JSON Format**: Clean, readable data display
- **Real-time Updates**: Refresh preview after data extraction

### ⚙️ Settings & Configuration
- **Default Paths**: Configure default file locations
- **Form Templates**: Set default PDF templates
- **Output Management**: Configure output directories
- **Application Info**: Version and feature information

## 🎨 Interface Guide

### Tab 1: File Selection
- **Form Type**: Choose between CRA or Schwab applications
- **Excel File**: Select your client data Excel file
- **PDF Template**: Choose the appropriate blank PDF form
- **Adoption Agreement**: (Optional) For CRA forms
- **Output Directory**: Where filled forms will be saved

### Tab 2: Data Preview
- **Extract Excel Data**: Extract and preview client information
- **Extract Adoption Data**: Extract employer information from adoption agreements
- **Data Display**: View all extracted data in JSON format
- **Refresh**: Update preview after new extractions

### Tab 3: Processing
- **Process Forms**: Start the form filling automation
- **Progress Bar**: Visual progress indicator
- **Processing Log**: Real-time status updates
- **Output Files**: List of generated PDF files
- **Open Output Folder**: Quick access to results

### Tab 4: Settings
- **Default Paths**: Configure default file locations
- **Application Information**: Version and feature details

## 🔧 Technical Requirements

### System Requirements
- **Python 3.7+** (automatically checked)
- **Windows 10+** (for .bat launcher)
- **macOS/Linux** (for Python script launcher)

### Dependencies (Auto-installed)
- **PyMuPDF**: PDF manipulation and form filling
- **pandas**: Excel file processing
- **openpyxl**: Excel file reading
- **pdfplumber**: PDF text extraction
- **tkinter**: GUI framework (included with Python)

## 📁 File Structure

```
Excel_to_pdf_auto_form_filling/
├── desktop_app.py              # Main desktop application
├── run_desktop_app.py          # Launcher script
├── run_desktop_app.bat         # Windows batch launcher
├── requirements.txt            # Python dependencies
├── DESKTOP_APP_README.md       # This documentation
├── field_templates/            # Template files
│   ├── excel_fields_template.json
│   ├── adoption_fields_template.json
│   └── defaults_template.json
├── sampleForms/                # Sample PDF templates
│   ├── Blank CRA Form.pdf
│   └── Shwab Blank Joint Application.pdf
└── PreFilledForms/             # Output directory
```

## 🚀 Usage Instructions

### Step 1: Launch Application
- **Windows**: Double-click `run_desktop_app.bat`
- **All Platforms**: Run `python run_desktop_app.py`

### Step 2: Select Files
1. Choose form type (CRA or Schwab)
2. Browse and select your Excel file
3. Select the appropriate PDF template
4. (Optional) Select adoption agreement for CRA forms
5. Choose output directory

### Step 3: Extract Data
1. Click "Extract Excel Data" to process client information
2. (For CRA) Click "Extract Adoption Data" to process employer information
3. Review extracted data in the Data Preview tab

### Step 4: Process Forms
1. Go to the Processing tab
2. Click "Process Forms" to start automation
3. Monitor progress in the log
4. View generated files in the output list

### Step 5: Access Results
1. Generated PDFs appear in the output list
2. Click "Open Output Folder" to access files
3. Review filled forms for accuracy

## 🛠️ Troubleshooting

### Common Issues

#### "Python not found" Error
- **Solution**: Install Python 3.7+ from [python.org](https://python.org)
- **Note**: Make sure to check "Add Python to PATH" during installation

#### "Missing dependencies" Error
- **Solution**: The launcher will automatically install dependencies
- **Manual**: Run `pip install -r requirements.txt`

#### "File not found" Errors
- **Check**: Ensure all required files exist in the correct locations
- **Templates**: Verify `field_templates/` and `sampleForms/` directories exist

#### Application Won't Start
- **Check**: Python version (must be 3.7+)
- **Try**: Running `python desktop_app.py` directly
- **Debug**: Check error messages in the console

### Getting Help

1. **Check Logs**: Review the Processing tab for error messages
2. **Verify Files**: Ensure all input files are valid and accessible
3. **Dependencies**: Make sure all Python packages are installed
4. **Permissions**: Check file and folder permissions

## 🔄 Updates and Maintenance

### Updating the Application
1. Replace `desktop_app.py` with new version
2. Update `requirements.txt` if needed
3. Restart the application

### Adding New Form Types
1. Create new filler class (similar to `CRAFieldBasedFiller`)
2. Add form type option in the GUI
3. Update processing logic in `process_forms()`

### Customizing Templates
1. Modify JSON files in `field_templates/`
2. Update default configurations
3. Test with sample data

## 📞 Support

For technical support or questions:
1. Check this documentation first
2. Review error messages in the application logs
3. Verify all requirements are met
4. Contact the development team with specific error details

## 🎉 Success Tips

### Best Practices
1. **Test with Sample Data**: Use provided sample files first
2. **Verify Excel Format**: Ensure Excel files match expected structure
3. **Check PDF Templates**: Use correct blank forms
4. **Review Output**: Always verify filled forms before submission

### Performance Tips
1. **Close Other Applications**: Free up system resources
2. **Use SSD Storage**: Faster file processing
3. **Batch Processing**: Process multiple forms in sequence
4. **Regular Updates**: Keep dependencies updated

---

**Version**: 1.0  
**Last Updated**: January 2025  
**Compatibility**: Python 3.7+, Windows 10+, macOS 10.14+, Linux


