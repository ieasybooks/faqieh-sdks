using Faqieh.Api;
using Faqieh.Client;
using Faqieh.Extensions;
using Faqieh.Model;
using Microsoft.Extensions.DependencyInjection;
using System.Text;
using System.Text.Json;

const long BIG = 9007199254740993;
void Check(bool value) { if (!value) throw new Exception("Contract assertion failed"); }
var services = new ServiceCollection();
services.AddLogging();
services.AddApi(options => options.AddApiHttpClients(client => client.BaseAddress = new Uri(Environment.GetEnvironmentVariable("FAQIEH_TEST_URL")!)));
using var provider = services.BuildServiceProvider();
var jsonOptions = provider.GetRequiredService<JsonSerializerOptionsProvider>().Options;
var speakers = provider.GetRequiredService<ISpeakersApi>();
var first = (await speakers.ListSpeakersAsync()).Ok()!;
Check(first.Data[0].Id == BIG && first.Data[0].Name == "العلم" && first.Data[0].Bio == null);
var second = (await speakers.ListSpeakersAsync(page: new(first.Pagination.NextPage!.Value))).Ok()!;
Check(second.Data[0].Id == BIG + 1 && second.Pagination.NextPage == null);
Check((await speakers.GetSpeakerAsync(BIG)).Ok()!.Data.Id == BIG);
var channels = provider.GetRequiredService<IChannelsApi>();
Check((await channels.ListChannelsAsync()).Ok()!.Data[0].Id == BIG);
Check((await channels.GetChannelAsync(BIG)).Ok()!.Data.Id == BIG);
var playlists = provider.GetRequiredService<IPlaylistsApi>();
var unfiltered = (await playlists.ListPlaylistsAsync()).Ok()!;
Check(unfiltered.Data[0].Id == BIG && unfiltered.Data[0].Kind == null && unfiltered.Data[0].Category == null);
Check(unfiltered.Data[1].Kind == "future_kind" && unfiltered.Data[1].Category == "future_category");
var detailPlaylist = (await playlists.GetPlaylistAsync(BIG)).Ok()!.Data;
Check(detailPlaylist.Id == BIG && detailPlaylist.Kind == null);
var filteredPlaylists = (await playlists.ListPlaylistsAsync(kind: new(PlaylistKind.Course), category: new(PlaylistCategory.FiqhGeneral), locale: new("en"))).Ok()!;
Check(filteredPlaylists.Data[0].Kind == "course" && filteredPlaylists.Data[0].KindLabel == "Courses & explanations");
Check(filteredPlaylists.Data[0].Category == "fiqh_general" && filteredPlaylists.Data[0].CategoryLabel == "General & Comparative Fiqh");
var classifiedJson = JsonSerializer.Serialize(filteredPlaylists.Data[0], jsonOptions);
Check(classifiedJson.Contains("\"kind\":\"course\"") && classifiedJson.Contains("\"category\":\"fiqh_general\""));
var nullJson = JsonSerializer.Serialize(detailPlaylist, jsonOptions);
Check(nullJson.Contains("\"kind\":null") && nullJson.Contains("\"category\":null"));
var partialJson = JsonSerializer.Serialize(new Playlist(BIG), jsonOptions);
Check(partialJson == $"{{\"id\":{BIG}}}");
var futureJson = JsonSerializer.Serialize(unfiltered.Data[1], jsonOptions);
Check(futureJson.Contains("\"kind\":\"future_kind\"") && futureJson.Contains("\"category\":\"future_category\""));
var media = provider.GetRequiredService<IMediaApi>();
Check((await media.ListMediaAsync()).Ok()!.Data[0].Id == BIG);
Check((await media.ListMediaAsync(kind: new(PlaylistKind.Course), category: new(PlaylistCategory.FiqhGeneral))).Ok()!.Data[0].Id == BIG);
Check((await media.GetMediumAsync(BIG)).Ok()!.Data.Id == BIG);
foreach (var status in new[] {404,429}) Check((int)(await speakers.GetSpeakerAsync(status)).StatusCode == status);
var search = await provider.GetRequiredService<ISearchApi>().SearchAsync(
    "العلم",
    speakerIds: new(new List<long>{42,43}),
    kinds: new(new List<PlaylistKind>{PlaylistKind.Course, PlaylistKind.Qa}),
    categories: new(new List<PlaylistCategory>{PlaylistCategory.FiqhGeneral, PlaylistCategory.Aqeedah}),
    publishedFrom: new(new DateOnly(2026,1,2)),
    facets: new(true),
    locale: new("en")
);
Check(search.IsOk && search.Ok()!.Query == "العلم");
var facets = search.Ok()!.Data["playlists"].Facets!;
Check(facets.Kinds![0].Value == "course" && facets.Kinds[0].Label == "Courses & explanations" && facets.Kinds[0].Count == 4);
Check(facets.Categories![0].Value == "fiqh_general" && facets.Categories[0].Label == "General & Comparative Fiqh" && facets.Categories[0].Count == 2);
var transcripts = provider.GetRequiredService<ITranscriptsApi>();
Check((await transcripts.ListTranscriptsAsync(42)).Ok()!.Data[0].Language == "ar");
var transcript = (await transcripts.GetTranscriptAsync(42,"ar")).Ok()!;
Check(transcript.Data.Segments[0].Id == BIG && transcript.Data.Segments[0].StartTime == 1.5m);
var next = (await transcripts.GetTranscriptAsync(42,"ar",page: new(transcript.Pagination.NextPage!.Value))).Ok()!;
Check(next.Data.Segments[0].Id == BIG+1 && next.Pagination.NextPage == null);
foreach (var format in new[] {"txt","srt","pdf"}) {
    var response = await transcripts.DownloadTranscriptAsync(42,"ar",format);
    Check(response.IsOk);
    using var bytes = new MemoryStream();
    await response.Ok()!.CopyToAsync(bytes);
    var expected = format == "pdf" ? Encoding.Latin1.GetBytes("%PDF-1.7\n\u0080\u00ff\0\n%%EOF\n") : Encoding.UTF8.GetBytes("العلم\n");
    Check(bytes.ToArray().SequenceEqual(expected));
}
var pending = await transcripts.DownloadTranscriptAsync(202,"ar","pdf");
Check(pending.IsAccepted && !pending.IsOk && pending.Accepted() != null);
