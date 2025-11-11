import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import dash
from dash import dcc, html, dash_table
from dash.dependencies import Input, Output

# =============================================================================
# DATA LOADING AND PREPROCESSING
# =============================================================================

## Define the file path of the dataset (Superstore sample data)
file_path = r"C:\Users\abhis\OneDrive\Desktop\Reatail Analyser\retail_dataset.xlsx"
# Read the Excel file into a pandas DataFrame
df = pd.read_excel(file_path)

# Data preprocessing
df['Total Revenue'] = df['Quantity'] * df['Price per Unit']
df['Profit Ratio'] = (df['Profit'] / df['Sales']) * 100
df['Date'] = pd.to_datetime(df['Date'])
df['Month Year'] = df['Date'].dt.to_period('M').astype(str)
df['Profit Margin'] = (df['Profit'] / df['Sales']) * 100

# Create sample data for demonstration if needed
if 'Product Name' not in df.columns:
    products = ['Laptop Pro', 'Smartphone X', 'Wireless Headphones', 'Gaming Mouse', 
                'Mechanical Keyboard', 'Monitor 27"', 'Tablet Air', 'Smart Watch']
    df['Product Name'] = np.random.choice(products, len(df))

# =============================================================================
# DASHBOARD LAYOUT WITH BLACK BACKGROUND & GLASS EFFECT
# =============================================================================

app = dash.Dash(__name__)

# Enhanced glass effect styling for black background
glass_style = {
    'background': 'rgba(0, 0, 0, 0.3)',
    'backdropFilter': 'blur(15px)',
    'borderRadius': '15px',
    'border': '1px solid rgba(255, 255, 255, 0.1)',
    'padding': '20px',
    'margin': '10px',
    'boxShadow': '0 8px 32px rgba(0, 0, 0, 0.4)',
    'transition': 'all 0.3s ease-in-out'
}

hover_style = {
    'transform': 'translateY(-5px)',
    'boxShadow': '0 12px 40px rgba(255, 255, 255, 0.1)',
    'border': '1px solid rgba(255, 255, 255, 0.2)'
}

app.layout = html.Div([
    # Header Section
    html.Div([
        html.H1("📊 Retail Store Analytics Dashboard", 
                style={'textAlign': 'center', 'color': 'white', 'marginBottom': '15px',
                       'fontSize': '2.8em', 'fontWeight': '700', 'textShadow': '2px 2px 4px rgba(0,0,0,0.5)'}),
        html.P("Comprehensive analysis of sales, profit, and customer trends", 
               style={'textAlign': 'center', 'color': 'rgba(255,255,255,0.8)', 
                      'fontSize': '18px', 'marginBottom': '10px'}),
        html.P("Real-time business intelligence and performance metrics", 
               style={'textAlign': 'center', 'color': 'rgba(255,255,255,0.6)', 
                      'fontSize': '14px'})
    ], style={
        'padding': '30px 20px', 
        'background': 'linear-gradient(135deg, #000000 0%, #1a1a1a 50%, #000000 100%)',
        'borderBottom': '1px solid rgba(255,255,255,0.1)'
    }),
    
    # KPI Cards Row
    html.Div([
        html.Div([
            html.Div([
                html.H3("💰 Total Revenue", style={'color': 'white', 'marginBottom': '10px', 'fontSize': '1.1em'}),
                html.H2(f"${df['Total Revenue'].sum():,.0f}", 
                       style={'color': '#4ECDC4', 'fontSize': '2.2em', 'fontWeight': '700',
                              'textShadow': '0 2px 4px rgba(0,0,0,0.3)'})
            ], style={'textAlign': 'center'})
        ], style={**glass_style, 'flex': '1', 'minWidth': '200px'}, className='kpi-card'),
        
        html.Div([
            html.Div([
                html.H3("📈 Total Sales", style={'color': 'white', 'marginBottom': '10px', 'fontSize': '1.1em'}),
                html.H2(f"${df['Sales'].sum():,.0f}", 
                       style={'color': '#45B7D1', 'fontSize': '2.2em', 'fontWeight': '700',
                              'textShadow': '0 2px 4px rgba(0,0,0,0.3)'})
            ], style={'textAlign': 'center'})
        ], style={**glass_style, 'flex': '1', 'minWidth': '200px'}, className='kpi-card'),
        
        html.Div([
            html.Div([
                html.H3("💹 Total Profit", style={'color': 'white', 'marginBottom': '10px', 'fontSize': '1.1em'}),
                html.H2(f"${df['Profit'].sum():,.0f}", 
                       style={'color': '#96CEB4', 'fontSize': '2.2em', 'fontWeight': '700',
                              'textShadow': '0 2px 4px rgba(0,0,0,0.3)'})
            ], style={'textAlign': 'center'})
        ], style={**glass_style, 'flex': '1', 'minWidth': '200px'}, className='kpi-card'),
        
        html.Div([
            html.Div([
                html.H3("🎯 Profit Ratio", style={'color': 'white', 'marginBottom': '10px', 'fontSize': '1.1em'}),
                html.H2(f"{df['Profit Ratio'].mean():.1f}%", 
                       style={'color': '#FECA57', 'fontSize': '2.2em', 'fontWeight': '700',
                              'textShadow': '0 2px 4px rgba(0,0,0,0.3)'})
            ], style={'textAlign': 'center'})
        ], style={**glass_style, 'flex': '1', 'minWidth': '200px'}, className='kpi-card')
    ], style={'display': 'flex', 'justifyContent': 'space-around', 'flexWrap': 'wrap', 
              'padding': '20px', 'gap': '15px'}),
    
    # Filter Section
    html.Div([
        html.Div([
            html.H4("🔍 Filter Dashboard Data", 
                   style={'color': 'white', 'marginBottom': '20px', 'textAlign': 'center',
                          'fontSize': '1.3em'}),
            html.Div([
                dcc.Dropdown(
                    id='category-filter',
                    options=[{'label': '📦 All Categories', 'value': 'All'}] + 
                            [{'label': f'📊 {cat}', 'value': cat} for cat in df['Product Category'].unique()],
                    value='All',
                    style={'width': '100%', 'maxWidth': '400px'},
                    clearable=False,
                    className='custom-dropdown'
                )
            ], style={'display': 'flex', 'justifyContent': 'center'})
        ], style={'textAlign': 'center'})
    ], style={**glass_style, 'margin': '20px'}),
    
    # First Row of Charts
    html.Div([
        # Revenue by Category
        html.Div([
            html.H4("📦 Revenue by Product Category", 
                   style={'color': 'white', 'marginBottom': '15px', 'textAlign': 'center',
                          'fontSize': '1.2em'}),
            dcc.Graph(id='revenue-by-category')
        ], style={**glass_style, 'flex': '1', 'minWidth': '45%'}, className='chart-container'),
        
        # Sales vs Profit by Category
        html.Div([
            html.H4("⚖️ Sales vs Profit Analysis", 
                   style={'color': 'white', 'marginBottom': '15px', 'textAlign': 'center',
                          'fontSize': '1.2em'}),
            dcc.Graph(id='sales-profit-category')
        ], style={**glass_style, 'flex': '1', 'minWidth': '45%'}, className='chart-container')
    ], style={'display': 'flex', 'flexWrap': 'wrap', 'justifyContent': 'space-around', 
              'gap': '15px', 'margin': '10px'}),
    
    # Second Row of Charts
    html.Div([
        # Monthly Sales Trend
        html.Div([
            html.H4("📈 Monthly Sales Trend", 
                   style={'color': 'white', 'marginBottom': '15px', 'textAlign': 'center',
                          'fontSize': '1.2em'}),
            dcc.Graph(id='monthly-sales-trend')
        ], style={**glass_style, 'flex': '1', 'minWidth': '45%'}, className='chart-container'),
        
        # Discount Analysis
        html.Div([
            html.H4("🎁 Discount Impact Analysis", 
                   style={'color': 'white', 'marginBottom': '15px', 'textAlign': 'center',
                          'fontSize': '1.2em'}),
            dcc.Graph(id='discount-analysis')
        ], style={**glass_style, 'flex': '1', 'minWidth': '45%'}, className='chart-container')
    ], style={'display': 'flex', 'flexWrap': 'wrap', 'justifyContent': 'space-around', 
              'gap': '15px', 'margin': '10px'}),
    
    # Third Row of Charts
    html.Div([
        # Profit Distribution
        html.Div([
            html.H4("📊 Profit Distribution", 
                   style={'color': 'white', 'marginBottom': '15px', 'textAlign': 'center',
                          'fontSize': '1.2em'}),
            dcc.Graph(id='profit-distribution')
        ], style={**glass_style, 'flex': '1', 'minWidth': '45%'}, className='chart-container'),
        
        # Gender-wise Performance
        html.Div([
            html.H4("👥 Performance by Gender", 
                   style={'color': 'white', 'marginBottom': '15px', 'textAlign': 'center',
                          'fontSize': '1.2em'}),
            dcc.Graph(id='gender-performance')
        ], style={**glass_style, 'flex': '1', 'minWidth': '45%'}, className='chart-container')
    ], style={'display': 'flex', 'flexWrap': 'wrap', 'justifyContent': 'space-around', 
              'gap': '15px', 'margin': '10px'}),
    
    # Interactive Data Table Section
    html.Div([
        html.Div([
            html.H4("📋 Detailed Transaction Data", 
                   style={'color': 'white', 'marginBottom': '20px', 'textAlign': 'center',
                          'fontSize': '1.3em'}),
            html.Div([
                html.Button("📥 Export Data", id="btn-export", 
                           style={**glass_style, 'marginRight': '10px', 'color': 'white', 
                                  'border': 'none', 'cursor': 'pointer', 'padding': '10px 20px'}),
                html.Button("🔄 Refresh", id="btn-refresh",
                           style={**glass_style, 'color': 'white', 'border': 'none', 
                                  'cursor': 'pointer', 'padding': '10px 20px'})
            ], style={'marginBottom': '15px', 'textAlign': 'center'}),
            dash_table.DataTable(
                id='data-table',
                columns=[
                    {"name": "Product", "id": "Product Name", "type": "text"},
                    {"name": "Category", "id": "Product Category", "type": "text"},
                    {"name": "Date", "id": "Date", "type": "datetime"},
                    {"name": "Sales ($)", "id": "Sales", "type": "numeric", "format": {"specifier": "$.2f"}},
                    {"name": "Profit ($)", "id": "Profit", "type": "numeric", "format": {"specifier": "$.2f"}},
                    {"name": "Margin %", "id": "Profit Margin", "type": "numeric", "format": {"specifier": ".1f"}},
                    {"name": "Quantity", "id": "Quantity", "type": "numeric"},
                    {"name": "Discount %", "id": "Discount", "type": "numeric", "format": {"specifier": ".1f"}}
                ],
                data=df.to_dict('records'),
                page_size=10,
                sort_action="native",
                filter_action="native",
                style_table={
                    'overflowX': 'auto',
                    'borderRadius': '10px',
                    'backgroundColor': 'rgba(0,0,0,0.3)'
                },
                style_header={
                    'backgroundColor': 'rgba(30, 30, 30, 0.8)',
                    'color': 'white',
                    'fontWeight': '600',
                    'border': '1px solid rgba(255, 255, 255, 0.1)',
                    'textAlign': 'center'
                },
                style_data={
                    'backgroundColor': 'rgba(20, 20, 20, 0.6)',
                    'color': 'white',
                    'border': '1px solid rgba(255, 255, 255, 0.05)'
                },
                style_data_conditional=[
                    {
                        'if': {'row_index': 'odd'},
                        'backgroundColor': 'rgba(40, 40, 40, 0.4)',
                    },
                    {
                        'if': {'filter_query': '{Profit} < 0', 'column_id': 'Profit'},
                        'color': '#FF6B6B',
                        'fontWeight': '600'
                    },
                    {
                        'if': {'filter_query': '{Profit} > 1000', 'column_id': 'Profit'},
                        'color': '#4ECDC4',
                        'fontWeight': '600'
                    },
                    {
                        'if': {'filter_query': '{Profit Margin} > 20', 'column_id': 'Profit Margin'},
                        'color': '#96CEB4',
                        'fontWeight': '600'
                    }
                ],
                style_cell={
                    'textAlign': 'center',
                    'padding': '12px',
                    'fontFamily': 'Arial, sans-serif',
                    'fontSize': '14px'
                },
                style_filter={
                    'backgroundColor': 'rgba(40, 40, 40, 0.8)',
                    'color': 'white',
                    'border': '1px solid rgba(255, 255, 255, 0.1)'
                }
            )
        ])
    ], style={**glass_style, 'margin': '20px'}, className='table-container'),
    
    # Footer Section
    html.Div([
        html.Div([
            html.Hr(style={'border': 'none', 'height': '1px', 'background': 'rgba(255,255,255,0.1)', 
                          'margin': '20px 0'}),
            html.Div([
                html.P("Developed by Abhishek P R", 
                       style={'color': 'rgba(255,255,255,0.7)', 'margin': '0', 
                              'fontSize': '16px', 'fontWeight': '500'})
            ], style={'textAlign': 'center', 'padding': '20px'})
        ])
    ], style={'marginTop': '40px', 'padding': '0 20px'})
    
], style={
    'background': 'linear-gradient(135deg, #000000 0%, #0a0a0a 50%, #000000 100%)',
    'minHeight': '100vh',
    'fontFamily': 'Arial, sans-serif',
    'backgroundAttachment': 'fixed'
})

# =============================================================================
# CUSTOM CSS FOR ENHANCED STYLING
# =============================================================================

app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>Retail Analytics Dashboard</title>
        {%favicon%}
        {%css%}
        <style>
            /* Custom Scrollbar */
            ::-webkit-scrollbar {
                width: 8px;
            }
            ::-webkit-scrollbar-track {
                background: rgba(255, 255, 255, 0.1);
                border-radius: 10px;
            }
            ::-webkit-scrollbar-thumb {
                background: rgba(255, 255, 255, 0.3);
                border-radius: 10px;
            }
            ::-webkit-scrollbar-thumb:hover {
                background: rgba(255, 255, 255, 0.5);
            }
            
            /* Hover Effects */
            .kpi-card:hover, .chart-container:hover, .table-container:hover {
                transform: translateY(-5px);
                box-shadow: 0 12px 40px rgba(255, 255, 255, 0.1);
                border: 1px solid rgba(255, 255, 255, 0.2);
            }
            
            /* Smooth Transitions */
            .kpi-card, .chart-container, .table-container {
                transition: all 0.3s ease-in-out;
            }
            
            /* Button Hover Effects */
            button:hover {
                transform: translateY(-2px);
                box-shadow: 0 6px 20px rgba(255, 255, 255, 0.1) !important;
                background: rgba(255, 255, 255, 0.15) !important;
            }
            
            /* Dropdown Styling */
            .custom-dropdown .Select-control {
                background: rgba(255, 255, 255, 0.1) !important;
                border: 1px solid rgba(255, 255, 255, 0.2) !important;
                border-radius: 10px !important;
                color: white !important;
            }
            
            .custom-dropdown .Select-value-label {
                color: white !important;
            }
            
            .custom-dropdown .Select-menu-outer {
                background: rgba(30, 30, 30, 0.95) !important;
                backdrop-filter: blur(10px);
                border: 1px solid rgba(255, 255, 255, 0.2) !important;
                color: white !important;
            }
            
            .custom-dropdown .Select-option {
                background: rgba(40, 40, 40, 0.8) !important;
                color: white !important;
            }
            
            .custom-dropdown .Select-option.is-focused {
                background: rgba(78, 205, 196, 0.3) !important;
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''

# =============================================================================
# CALLBACK FUNCTIONS WITH ENHANCED INTERACTIVITY
# =============================================================================

@app.callback(
    [Output('revenue-by-category', 'figure'),
     Output('sales-profit-category', 'figure'),
     Output('monthly-sales-trend', 'figure'),
     Output('discount-analysis', 'figure'),
     Output('profit-distribution', 'figure'),
     Output('gender-performance', 'figure'),
     Output('data-table', 'data')],
    [Input('category-filter', 'value')]
)
def update_dashboard(selected_category):
    # Filter data based on selection
    if selected_category == 'All':
        filtered_df = df
    else:
        filtered_df = df[df['Product Category'] == selected_category]
    
    # =========================================================================
    # 1. REVENUE BY CATEGORY CHART
    # =========================================================================
    category_revenue = filtered_df.groupby('Product Category')['Total Revenue'].sum().reset_index()
    fig1 = px.bar(
        category_revenue, 
        x='Product Category', 
        y='Total Revenue',
        color='Product Category',
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    fig1.update_traces(
        hovertemplate="<b>%{x}</b><br>Revenue: $%{y:,.0f}<extra></extra>",
        marker_line_width=0
    )
    fig1.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        showlegend=False,
        xaxis_title="",
        yaxis_title="Total Revenue ($)",
        hoverlabel=dict(bgcolor="rgba(0,0,0,0.8)", font_color="white", font_size=12)
    )
    
    # =========================================================================
    # 2. SALES VS PROFIT BY CATEGORY
    # =========================================================================
    cat_data = filtered_df.groupby('Product Category')[['Sales','Profit']].sum().reset_index()
    fig2 = px.bar(
        cat_data, 
        x='Product Category',
        y=['Sales','Profit'],
        barmode='group',
        color_discrete_sequence=['#4ECDC4', '#FF6B6B']
    )
    fig2.update_traces(
        hovertemplate="<b>%{x}</b><br>%{data.name}: $%{y:,.0f}<extra></extra>"
    )
    fig2.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        xaxis_title="",
        yaxis_title="Amount ($)",
        hoverlabel=dict(bgcolor="rgba(0,0,0,0.8)", font_color="white", font_size=12)
    )
    
    # =========================================================================
    # 3. MONTHLY SALES TREND
    # =========================================================================
    monthly_sales = filtered_df.groupby('Month Year')['Sales'].sum().reset_index()
    fig3 = px.line(
        monthly_sales,
        x='Month Year',
        y='Sales',
        markers=True,
        line_shape='spline'
    )
    fig3.update_traces(
        line=dict(width=4, color='#4ECDC4'),
        marker=dict(size=8, color='#FFFFFF'),
        hovertemplate="<b>%{x}</b><br>Sales: $%{y:,.0f}<extra></extra>"
    )
    fig3.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        xaxis_title="Month",
        yaxis_title="Sales ($)",
        hoverlabel=dict(bgcolor="rgba(0,0,0,0.8)", font_color="white", font_size=12)
    )
    
    # =========================================================================
    # 4. DISCOUNT ANALYSIS
    # =========================================================================
    discount_impact = filtered_df.groupby('Product Category').agg({
        'Discount': 'mean',
        'Profit': 'mean'
    }).reset_index()
    
    fig4 = px.scatter(
        discount_impact,
        x='Discount',
        y='Profit',
        size='Profit',
        color='Product Category',
        hover_name='Product Category',
        size_max=40
    )
    fig4.update_traces(
        hovertemplate="<b>%{hovertext}</b><br>Discount: %{x:.1f}%<br>Avg Profit: $%{y:.2f}<extra></extra>"
    )
    fig4.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        xaxis_title="Average Discount (%)",
        yaxis_title="Average Profit ($)",
        hoverlabel=dict(bgcolor="rgba(0,0,0,0.8)", font_color="white", font_size=12)
    )
    
    # =========================================================================
    # 5. PROFIT DISTRIBUTION
    # =========================================================================
    fig5 = px.histogram(
        filtered_df,
        x='Profit',
        nbins=30,
        color_discrete_sequence=['#FF6B6B'],
        opacity=0.8
    )
    fig5.update_traces(
        hovertemplate="<b>Profit Range</b><br>Count: %{y}<br>Profit: $%{x:.2f}<extra></extra>",
        marker_line_width=0
    )
    fig5.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        xaxis_title="Profit ($)",
        yaxis_title="Frequency",
        hoverlabel=dict(bgcolor="rgba(0,0,0,0.8)", font_color="white", font_size=12)
    )
    
    # =========================================================================
    # 6. GENDER PERFORMANCE
    # =========================================================================
    gen_data = filtered_df.groupby('Gender')[['Sales','Profit']].sum().reset_index()
    fig6 = px.bar(
        gen_data, 
        x='Gender',
        y=['Sales','Profit'],
        barmode='group',
        color_discrete_sequence=['#45B7D1', '#FECA57']
    )
    fig6.update_traces(
        hovertemplate="<b>%{x}</b><br>%{data.name}: $%{y:,.0f}<extra></extra>"
    )
    fig6.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        xaxis_title="Gender",
        yaxis_title="Amount ($)",
        hoverlabel=dict(bgcolor="rgba(0,0,0,0.8)", font_color="white", font_size=12)
    )
    
    # =========================================================================
    # 7. DATA TABLE DATA
    # =========================================================================
    table_data = filtered_df.to_dict('records')
    
    return fig1, fig2, fig3, fig4, fig5, fig6, table_data

# =============================================================================
# RUN THE DASHBOARD
# =============================================================================

if __name__ == '__main__':
    print("🚀 Starting Enhanced Retail Dashboard...")
    print("🎨 Features:")
    print("   • Black background with glass morphism effects")
    print("   • Interactive data table with filtering & sorting")
    print("   • Enhanced hover effects and animations")
    print("   • Clean footer with developer credit")
    print("📊 Dashboard will be available at: http://127.0.0.1:8050/")
    app.run(debug=True, port=8050)