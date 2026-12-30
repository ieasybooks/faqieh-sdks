# Faqieh.Model.AudioDownload
Hosted audio metadata for audio_url, null for missing, empty or untyped audio. Verify the MIME type and byte count even when checksum is null. Verify MD5 only when present. Resume only if size, MIME type and checksum (including null) are unchanged and the server confirms the same strong ETag and requested byte range. Otherwise start a fresh transfer.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Bytes** | **long** |  | 
**ContentType** | **string** | Audio MIME type, possibly with parameters. | 
**Checksum** | **string** | Active Storage Base64-encoded MD5 when available. | 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

