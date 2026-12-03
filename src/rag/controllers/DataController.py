from .BaseController import BaseController
from fastapi import FastAPI, APIRouter, Depends, UploadFile

#Control uploaded data validation
class DataController(BaseController):
    
    def __init__(self):
        # Inherits get settings from BaseController
        super().__init__()
        self.size_scale = 1048576 #Convert MB to bytes
        
    def validate_uploaded_file(self, file: UploadFile):
        
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False, "file_type_not_supported"
        if file.size > self.app_settings.FILE_MAX_SIZE * self.size_scale:
            return False, "file_size_exceeded"
        
        return True, "success"
        
    