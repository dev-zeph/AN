import React, { useState } from 'react';
import axios from 'axios';
import {
  FileUploader,
  TextInput,
  Form,
  Button,
  Stack,
  InlineNotification,
  Tile
} from '@carbon/react';

const DocumentUpload = () => {
  const [file, setFile] = useState(null);
  const [title, setTitle] = useState('');
  const [caseNumber, setCaseNumber] = useState('');
  const [clientName, setClientName] = useState('');
  const [location, setLocation] = useState('');
  const [judgeName, setJudgeName] = useState('');
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    setFile(selectedFile);
  };

  const handleUpload = async (e) => {
    e.preventDefault();
    
    if (!file) {
      setError('Please select a file to upload');
      return;
    }

    setIsUploading(true);
    setError('');
    setSuccess('');

    const formData = new FormData();
    formData.append('file', file);
    formData.append('title', title);
    formData.append('case_number', caseNumber);
    formData.append('client_name', clientName);
    formData.append('location', location);
    formData.append('judge_name', judgeName);

    try {
      const token = localStorage.getItem('token');
      await axios.post('http://localhost:8000/upload', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
          Authorization: `Bearer ${token}`
        }
      });

      setSuccess('Document uploaded successfully!');
      // Reset form
      setFile(null);
      setTitle('');
      setCaseNumber('');
      setClientName('');
      setLocation('');
      setJudgeName('');
      
      // Reset file input
      const fileInput = document.getElementById('file-upload');
      if (fileInput) {
        fileInput.value = '';
      }
    } catch (err) {
      setError('Failed to upload document. Please try again.');
      console.error('Upload error:', err);
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <Tile className="upload-container">
      <h3>Upload Legal Document</h3>
      
      {error && (
        <InlineNotification
          kind="error"
          title="Error:"
          subtitle={error}
          hideCloseButton
          className="upload-notification"
        />
      )}
      
      {success && (
        <InlineNotification
          kind="success"
          title="Success:"
          subtitle={success}
          hideCloseButton
          className="upload-notification"
        />
      )}
      
      <Form onSubmit={handleUpload}>
        <Stack gap={7}>
          <FileUploader
            labelTitle="Upload document"
            labelDescription="Only PDF, DOCX, or TXT files. Max 10MB."
            buttonLabel="Add file"
            filenameStatus="edit"
            accept={['.pdf', '.docx', '.txt']}
            multiple={false}
            disabled={isUploading}
            onChange={handleFileChange}
            id="file-upload"
          />
          
          <TextInput
            id="title"
            labelText="Document Title"
            placeholder="Enter document title"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            required
          />
          
          <TextInput
            id="case-number"
            labelText="Case Number"
            placeholder="Enter case number"
            value={caseNumber}
            onChange={(e) => setCaseNumber(e.target.value)}
            required
          />
          
          <TextInput
            id="client-name"
            labelText="Client Name"
            placeholder="Enter client name"
            value={clientName}
            onChange={(e) => setClientName(e.target.value)}
            required
          />
          
          <TextInput
            id="location"
            labelText="Location"
            placeholder="Enter location"
            value={location}
            onChange={(e) => setLocation(e.target.value)}
          />
          
          <TextInput
            id="judge-name"
            labelText="Judge Name"
            placeholder="Enter judge name"
            value={judgeName}
            onChange={(e) => setJudgeName(e.target.value)}
          />
          
          <Button
            type="submit"
            kind="primary"
            disabled={isUploading}
          >
            {isUploading ? 'Uploading...' : 'Upload Document'}
          </Button>
        </Stack>
      </Form>
    </Tile>
  );
};

export default DocumentUpload;
