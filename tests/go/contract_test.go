package contract

import (
	"bytes"
	"context"
	faqieh "github.com/ieasybooks/faqieh-sdks/sdks/go"
	"io"
	"os"
	"testing"
)

func TestPublicAPI(t *testing.T) {
	const big int64 = 9007199254740993
	config := faqieh.NewConfiguration()
	config.Servers = faqieh.ServerConfigurations{{URL: os.Getenv("FAQIEH_TEST_URL")}}
	api := faqieh.NewAPIClient(config)
	ctx := context.Background()
	first, _, err := api.SpeakersAPI.ListSpeakers(ctx).Execute()
	if err != nil {
		t.Fatal(err)
	}
	if first.Data[0].Id != big || first.Data[0].GetName() != "العلم" || first.Data[0].Bio.Get() != nil {
		t.Fatal(first)
	}
	second, _, err := api.SpeakersAPI.ListSpeakers(ctx).Page(first.Pagination.GetNextPage()).Execute()
	if err != nil || second.Data[0].Id != big+1 || second.Pagination.NextPage.Get() != nil {
		t.Fatal(second, err)
	}
	speaker, _, err := api.SpeakersAPI.GetSpeaker(ctx, big).Execute()
	if err != nil || speaker.Data.Id != big {
		t.Fatal(speaker, err)
	}
	channels, _, err := api.ChannelsAPI.ListChannels(ctx).Execute()
	if err != nil || channels.Data[0].Id != big {
		t.Fatal(channels, err)
	}
	channel, _, err := api.ChannelsAPI.GetChannel(ctx, big).Execute()
	if err != nil || channel.Data.Id != big {
		t.Fatal(channel, err)
	}
	playlists, _, err := api.PlaylistsAPI.ListPlaylists(ctx).Execute()
	if err != nil || playlists.Data[0].Id != big {
		t.Fatal(playlists, err)
	}
	playlist, _, err := api.PlaylistsAPI.GetPlaylist(ctx, big).Execute()
	if err != nil || playlist.Data.Id != big {
		t.Fatal(playlist, err)
	}
	media, _, err := api.MediaAPI.ListMedia(ctx).Execute()
	if err != nil || media.Data[0].Id != big {
		t.Fatal(media, err)
	}
	medium, _, err := api.MediaAPI.GetMedium(ctx, big).Execute()
	if err != nil || medium.Data.Id != big {
		t.Fatal(medium, err)
	}
	for _, status := range []int{404, 429} {
		_, response, err := api.SpeakersAPI.GetSpeaker(ctx, int64(status)).Execute()
		if err == nil || response.StatusCode != status {
			t.Fatal("HTTP error ignored", response, err)
		}
	}
	if _, _, err := api.SearchAPI.Search(ctx).Q("العلم").SpeakerIds([]int64{42, 43}).PublishedFrom("2026-01-02").Execute(); err != nil {
		t.Fatal(err)
	}
	summaries, _, err := api.TranscriptsAPI.ListTranscripts(ctx, 42).Execute()
	if err != nil || summaries.Data[0].Language != "ar" {
		t.Fatal(summaries, err)
	}
	transcript, _, err := api.TranscriptsAPI.GetTranscript(ctx, 42, "ar").Execute()
	if err != nil || transcript.Data.Segments[0].Id != big || transcript.Data.Segments[0].GetStartTime() != 1.5 {
		t.Fatal(transcript, err)
	}
	next, _, err := api.TranscriptsAPI.GetTranscript(ctx, 42, "ar").Page(transcript.Pagination.GetNextPage()).Execute()
	if err != nil || next.Data.Segments[0].Id != big+1 || next.Pagination.NextPage.Get() != nil {
		t.Fatal(next, err)
	}
	for _, format := range []string{"txt", "srt", "pdf"} {
		file, response, err := api.TranscriptsAPI.DownloadTranscript(ctx, 42, "ar", format).Execute()
		if err != nil || response.StatusCode != 200 {
			t.Fatal(response, err)
		}
		data, err := io.ReadAll(file)
		file.Close()
		os.Remove(file.Name())
		expected := []byte("العلم\n")
		if format == "pdf" {
			expected = []byte("%PDF-1.7\n\x80\xff\x00\n%%EOF\n")
		}
		if err != nil || !bytes.Equal(data, expected) {
			t.Fatalf("download %s: %q %v", format, data, err)
		}
	}
	file, response, err := api.TranscriptsAPI.DownloadTranscript(ctx, 202, "ar", "pdf").Execute()
	if err != nil || response.StatusCode != 202 {
		t.Fatal(response, err)
	}
	if file != nil {
		file.Close()
		os.Remove(file.Name())
	}
}
