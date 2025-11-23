# -----------------------
# Sensitive DICOM tags configuration
# -----------------------
SENSITIVE_TAGS = [
    # =============================================
    # PATIENT IDENTIFICATION & DEMOGRAPHICS
    # =============================================
    'PatientName',
    'PatientID',
    'PatientBirthDate',
    'PatientBirthTime',
    'PatientSex',
    'PatientAge',
    'PatientSize',
    'PatientWeight',
    'PatientAddress',
    'PatientMotherBirthName',
    'OtherPatientIDs',
    'OtherPatientNames',
    'PatientTelephoneNumbers',
    'PatientInsurancePlanCodeSequence',
    'PatientReligiousPreference',
    'PatientComments',
    
    # =============================================
    # STUDY IDENTIFIERS & DESCRIPTORS
    # =============================================
    'StudyDate',
    'StudyTime',
    'StudyID',
    'StudyInstanceUID',
    'StudyDescription',
    'AccessionNumber',
    'ReferringPhysicianName',
    'ReferringPhysicianAddress',
    'ReferringPhysicianTelephoneNumbers',
    
    # =============================================
    # SERIES IDENTIFIERS & DESCRIPTORS
    # =============================================
    'SeriesDate',
    'SeriesTime',
    'SeriesDescription',
    'SeriesInstanceUID',
    'SeriesNumber',
    'ProtocolName',
    'FrameOfReferenceUID',
    
    # =============================================
    # INSTANCE/IMAGE IDENTIFIERS
    # =============================================
    'InstanceCreationDate',
    'InstanceCreationTime',
    'SOPInstanceUID',
    'InstanceNumber',
    
    # =============================================
    # INSTITUTION & DEPARTMENT INFO
    # =============================================
    'InstitutionName',
    'InstitutionAddress',
    'InstitutionCodeSequence',
    'InstitutionalDepartmentName',
    'InstitutionalDepartmentTypeCodeSequence',
    
    # =============================================
    # PHYSICIAN & OPERATOR INFO
    # =============================================
    'PerformingPhysicianName',
    'OperatorsName',
    'NameOfPhysiciansReadingStudy',
    'PhysiciansOfRecord',
    'PhysiciansReadingStudyIdentificationSequence',
    
    # =============================================
    # EQUIPMENT & MANUFACTURER INFO
    # =============================================
    'Manufacturer',
    'ManufacturerModelName',
    'DeviceSerialNumber',
    'StationName',
    'InstitutionalDepartmentName',
    'SoftwareVersions',
    'GantryID',
    'PlateID',
    'DetectorID',
    'DateOfLastDetectorCalibration',
    'TimeOfLastDetectorCalibration',
    
    # =============================================
    # ACQUISITION CONTEXT & DATES
    # =============================================
    'AcquisitionDate',
    'AcquisitionTime',
    'ContentDate',
    'ContentTime',
    'PerformedProcedureStepStartDate',
    'PerformedProcedureStepStartTime',
    'PerformedProcedureStepEndDate',
    'PerformedProcedureStepEndTime',
    'PerformedProcedureStepID',
    'PerformedProcedureStepDescription',
    
    # =============================================
    # PRIVATE TAGS & CREATOR
    # =============================================
    'PrivateCreator',
    'PrivateGroup',
    
    # =============================================
    # SCHEDULING & REQUEST INFO
    # =============================================
    'RequestingPhysician',
    'RequestingService',
    'RequestedProcedureDescription',
    'RequestedProcedureCodeSequence',
    'ScheduledProcedureStepDescription',
    'ScheduledProcedureStepID',
    'ScheduledPerformingPhysicianName',
    'ScheduledProcedureStepStartDate',
    'ScheduledProcedureStepStartTime',
    'ScheduledProcedureStepLocation',
    
    # =============================================
    # DICOM DIRECTORIES & FILESYSTEM
    # =============================================
    'DirectoryRecordSequence',
    'FileSetID',
    
    # =============================================
    # VISIT & ADMISSION INFO
    # =============================================
    'AdmittingDiagnosesDescription',
    'AdmittingDiagnosesCodeSequence',
    'PatientState',
    'PregnancyStatus',
    'MedicalAlerts',
    'ContrastAllergies',
    'SpecialNeeds',
    
    # =============================================
    # ADDITIONAL IDENTIFIERS
    # =============================================
    'IssuerOfPatientID',
    'IssuerOfPatientIDQualifiersSequence',
    'SourceApplicationEntityTitle',
    'ImplementationClassUID',
    'ImplementationVersionName'
]
