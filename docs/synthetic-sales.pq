// Migration aid for the included synthetic CSV.
// Create a text parameter named SalesCsvPath containing the absolute local file path.
let
    Source = Csv.Document(File.Contents(SalesCsvPath), [Delimiter=",", Columns=5, Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Renamed = Table.RenameColumns(Headers, {{"brench", "branch"}}),
    Types = Table.TransformColumnTypes(Renamed, {
        {"date", type date},
        {"branch", type text},
        {"payment_type", type text},
        {"product_id", type text},
        {"net_sales", Currency.Type}
    }, "en-US")
in
    Types
