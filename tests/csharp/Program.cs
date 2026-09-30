using Faqieh.Api;
using Faqieh.Client;
using Faqieh.Extensions;
using Microsoft.Extensions.DependencyInjection;
using System.Text;

const long BIG = 9007199254740993;
void Check(bool value) { if (!value) throw new Exception("Contract assertion failed"); }
var services = new ServiceCollection();
services.AddLogging();
services.AddApi(options => options.AddApiHttpClients(client => client.BaseAddress = new Uri(Environment.GetEnvironmentVariable("FAQIEH_TEST_URL")!)));
using var provider = services.BuildServiceProvider();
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
Check((await playlists.ListPlaylistsAsync()).Ok()!.Data[0].Id == BIG);
Check((await playlists.GetPlaylistAsync(BIG)).Ok()!.Data.Id == BIG);
var media = provider.GetRequiredService<IMediaApi>();
Check((await media.ListMediaAsync()).Ok()!.Data[0].Id == BIG);
Check((await media.GetMediumAsync(BIG)).Ok()!.Data.Id == BIG);
foreach (var status in new[] {404,429}) Check((int)(await speakers.GetSpeakerAsync(status)).StatusCode == status);
var search = await provider.GetRequiredService<ISearchApi>().SearchAsync("العلم", speakerIds: new(new List<long>{42,43}), publishedFrom: new(new DateOnly(2026,1,2)));
Check(search.IsOk && search.Ok()!.Query == "العلم");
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
