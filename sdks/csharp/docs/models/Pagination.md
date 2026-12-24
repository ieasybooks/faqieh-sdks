# Faqieh.Model.Pagination
Page metadata. Collection and default transcript responses include the full set; transcript search responses include only `next_page`. In search mode `total_pages` is capped at 100 and `next_page` is null on the last served page, while `total_count` (and the `X-Total-Count` header) keep the full hit count — so `total_pages` can be smaller than `ceil(total_count / per_page)` on deep result sets.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**CurrentPage** | **long** |  | [optional] 
**PerPage** | **long** |  | [optional] 
**TotalCount** | **long** |  | [optional] 
**TotalPages** | **long** |  | [optional] 
**NextPage** | **long** |  | [optional] 
**PrevPage** | **long** |  | [optional] 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

