"use client"

type DishRow = {
  dish_name?: string
  number_sold?: number
  revenue?: number
  profit?: number
  profit_margin?: number
  category?: string
}

type Props = {
  rows?: DishRow[]
}

export default function DishLevelTable({ rows = [] }: Props) {

  const safeRows =
    rows.length > 0
      ? rows
      : [
          {
            dish_name: "No Data Available",
            number_sold: 0,
            revenue: 0,
            profit: 0,
            profit_margin: 0,
            category: "-"
          }
        ]

  const formatValue = (
    value?: number,
    suffix = ""
  ) => {
    if (value === undefined || value === null) {
      return `0${suffix}`
    }
    return `${value.toLocaleString()}${suffix}`
  }

  // 🎯 Category color mapping (CORE CHANGE)
  const getCategoryStyle = (category?: string) => {
    switch (category) {
      case "Star":
        return "bg-green-500/10 text-green-500 border-green-500/20"

      case "Puzzle":
        return "bg-blue-500/10 text-blue-500 border-blue-500/20"

      case "Plowhorse":
        return "bg-yellow-500/10 text-yellow-500 border-yellow-500/20"

      case "Dud":
        return "bg-red-500/10 text-red-500 border-red-500/20"

      default:
        return "bg-muted text-muted-foreground border-border"
    }
  }

  return (
    <div className="space-y-6">

      {/* Header */}
      <div>
        <h2 className="text-2xl font-bold text-foreground">
          Dish-Level Performance Table
        </h2>

        <p className="text-muted-foreground mt-2">
          Detailed profitability and sales analysis for each menu item.
        </p>
      </div>

      {/* Table */}
      <div className="bg-card border border-border rounded-2xl shadow-sm overflow-hidden transition-colors duration-300">

        <div className="overflow-x-auto">
          <table className="w-full text-sm">

            {/* Table Head */}
            <thead className="bg-muted/50 border-b border-border">
              <tr>
                <th className="text-left px-6 py-4 text-foreground font-semibold">
                  Dish Name
                </th>

                <th className="text-left px-6 py-4 text-foreground font-semibold">
                  Number Sold
                </th>

                <th className="text-left px-6 py-4 text-foreground font-semibold">
                  Revenue (OMR)
                </th>

                <th className="text-left px-6 py-4 text-foreground font-semibold">
                  Profit (OMR)
                </th>

                <th className="text-left px-6 py-4 text-foreground font-semibold">
                  Profit Margin %
                </th>

                <th className="text-left px-6 py-4 text-foreground font-semibold">
                  Category
                </th>
              </tr>
            </thead>

            {/* Table Body */}
            <tbody>
              {safeRows.map((row, index) => (
                <tr
                  key={index}
                  className="border-b border-border hover:bg-muted/30 transition"
                >
                  <td className="px-6 py-4 text-foreground font-medium">
                    {row.dish_name}
                  </td>

                  <td className="px-6 py-4 text-muted-foreground">
                    {formatValue(row.number_sold)}
                  </td>

                  <td className="px-6 py-4 text-muted-foreground">
                    {formatValue(row.revenue)}
                  </td>

                  <td className="px-6 py-4 text-muted-foreground">
                    {formatValue(row.profit)}
                  </td>

                  <td className="px-6 py-4 text-muted-foreground">
                    {formatValue(row.profit_margin, "%")}
                  </td>

                  <td className="px-6 py-4">
                    <span
                      className={`px-3 py-1 rounded-full text-xs border font-medium ${getCategoryStyle(
                        row.category
                      )}`}
                    >
                      {row.category}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>

          </table>
        </div>
      </div>
    </div>
  )
}