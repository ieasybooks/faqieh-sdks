#[cfg(test)]
mod tests {
    use faqieh::{
        apis::{
            channels_api::*, configuration, media_api::*, playlists_api::*, search_api::*,
            speakers_api::*, transcripts_api::*, Error,
        },
        models::{PlaylistCategory, PlaylistKind},
    };
    const BIG: i64 = 9007199254740993;

    #[tokio::test]
    async fn public_api() {
        let config = configuration::Configuration {
            base_path: std::env::var("FAQIEH_TEST_URL").unwrap(),
            ..Default::default()
        };
        let first = list_speakers(&config, ListSpeakersParams::default())
            .await
            .unwrap();
        assert_eq!(first.data[0].id, BIG);
        assert_eq!(first.data[0].name.as_deref(), Some("العلم"));
        assert_eq!(first.data[0].bio, Some(None));
        let second = list_speakers(
            &config,
            ListSpeakersParams {
                page: first.pagination.next_page.flatten(),
                ..Default::default()
            },
        )
        .await
        .unwrap();
        assert_eq!(second.data[0].id, BIG + 1);
        assert_eq!(second.pagination.next_page, Some(None));
        assert_eq!(
            get_speaker(
                &config,
                GetSpeakerParams {
                    id: BIG,
                    ..Default::default()
                }
            )
            .await
            .unwrap()
            .data
            .id,
            BIG
        );
        assert_eq!(
            list_channels(&config, ListChannelsParams::default())
                .await
                .unwrap()
                .data[0]
                .id,
            BIG
        );
        assert_eq!(
            get_channel(
                &config,
                GetChannelParams {
                    id: BIG,
                    ..Default::default()
                }
            )
            .await
            .unwrap()
            .data
            .id,
            BIG
        );
        let unfiltered = list_playlists(&config, ListPlaylistsParams::default())
            .await
            .unwrap();
        assert_eq!(unfiltered.data[0].id, BIG);
        assert_eq!(unfiltered.data[0].kind, Some(None));
        assert_eq!(unfiltered.data[0].category, Some(None));
        assert_eq!(
            unfiltered.data[1].kind.as_ref().and_then(|v| v.as_deref()),
            Some("future_kind")
        );
        assert_eq!(
            unfiltered.data[1]
                .category
                .as_ref()
                .and_then(|v| v.as_deref()),
            Some("future_category")
        );
        let filtered_playlists = list_playlists(
            &config,
            ListPlaylistsParams {
                kind: Some(PlaylistKind::Course),
                category: Some(PlaylistCategory::FiqhGeneral),
                locale: Some("en".into()),
                ..Default::default()
            },
        )
        .await
        .unwrap();
        assert_eq!(
            filtered_playlists.data[0]
                .kind
                .as_ref()
                .and_then(|v| v.as_deref()),
            Some("course")
        );
        assert_eq!(
            filtered_playlists.data[0]
                .kind_label
                .as_ref()
                .and_then(|v| v.as_deref()),
            Some("Courses & explanations")
        );
        assert_eq!(
            filtered_playlists.data[0]
                .category
                .as_ref()
                .and_then(|v| v.as_deref()),
            Some("fiqh_general")
        );
        assert_eq!(
            filtered_playlists.data[0]
                .category_label
                .as_ref()
                .and_then(|v| v.as_deref()),
            Some("General & Comparative Fiqh")
        );
        assert_eq!(
            get_playlist(
                &config,
                GetPlaylistParams {
                    id: BIG,
                    ..Default::default()
                }
            )
            .await
            .unwrap()
            .data
            .kind,
            Some(None)
        );
        assert_eq!(
            list_media(&config, ListMediaParams::default())
                .await
                .unwrap()
                .data[0]
                .id,
            BIG
        );
        assert_eq!(
            list_media(
                &config,
                ListMediaParams {
                    kind: Some(PlaylistKind::Course),
                    category: Some(PlaylistCategory::FiqhGeneral),
                    ..Default::default()
                }
            )
            .await
            .unwrap()
            .data[0]
                .id,
            BIG
        );
        assert_eq!(
            get_medium(
                &config,
                GetMediumParams {
                    id: BIG,
                    ..Default::default()
                }
            )
            .await
            .unwrap()
            .data
            .id,
            BIG
        );
        for status in [404, 429] {
            match get_speaker(
                &config,
                GetSpeakerParams {
                    id: status,
                    ..Default::default()
                },
            )
            .await
            {
                Err(Error::ResponseError(response)) => {
                    assert_eq!(response.status.as_u16(), status as u16)
                }
                result => panic!("HTTP error ignored: {:?}", result),
            }
        }
        let found = search(
            &config,
            SearchParams {
                q: "العلم".into(),
                speaker_ids: Some(vec![42, 43]),
                kinds: Some(vec![PlaylistKind::Course, PlaylistKind::Qa]),
                categories: Some(vec![
                    PlaylistCategory::FiqhGeneral,
                    PlaylistCategory::Aqeedah,
                ]),
                published_from: Some("2026-01-02".parse().unwrap()),
                facets: Some(true),
                locale: Some("en".into()),
                ..Default::default()
            },
        )
        .await
        .unwrap();
        let facets = found.data["playlists"].facets.as_ref().unwrap();
        assert_eq!(facets.kinds[0].value, "course");
        assert_eq!(facets.kinds[0].label, "Courses & explanations");
        assert_eq!(facets.kinds[0].count, 4);
        assert_eq!(facets.categories[0].value, "fiqh_general");
        assert_eq!(facets.categories[0].label, "General & Comparative Fiqh");
        assert_eq!(facets.categories[0].count, 2);
        assert_eq!(
            list_transcripts(
                &config,
                ListTranscriptsParams {
                    medium_id: 42,
                    ..Default::default()
                }
            )
            .await
            .unwrap()
            .data[0]
                .language,
            "ar"
        );
        let params = GetTranscriptParams {
            medium_id: 42,
            language: "ar".into(),
            ..Default::default()
        };
        let transcript = get_transcript(&config, params.clone()).await.unwrap();
        assert_eq!(transcript.data.segments[0].id, BIG);
        assert_eq!(transcript.data.segments[0].start_time, Some(1.5));
        let next = get_transcript(
            &config,
            GetTranscriptParams {
                page: transcript.pagination.unwrap().next_page.flatten(),
                ..params
            },
        )
        .await
        .unwrap();
        assert_eq!(next.data.segments[0].id, BIG + 1);
        assert_eq!(next.pagination.unwrap().next_page, Some(None));
        for format in ["txt", "srt", "pdf"] {
            let response = download_transcript(
                &config,
                DownloadTranscriptParams {
                    medium_id: 42,
                    language: "ar".into(),
                    format: format.into(),
                },
            )
            .await
            .unwrap();
            assert_eq!(response.status().as_u16(), 200);
            let bytes = response.bytes().await.unwrap();
            let expected: &[u8] = if format == "pdf" {
                b"%PDF-1.7\n\x80\xff\x00\n%%EOF\n"
            } else {
                "العلم\n".as_bytes()
            };
            assert_eq!(bytes.as_ref(), expected);
        }
        let pending = download_transcript(
            &config,
            DownloadTranscriptParams {
                medium_id: 202,
                language: "ar".into(),
                format: "pdf".into(),
            },
        )
        .await
        .unwrap();
        assert_eq!(pending.status().as_u16(), 202);
        assert!(pending.text().await.unwrap().contains("preparing"));
    }
}
